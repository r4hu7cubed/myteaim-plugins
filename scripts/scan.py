"""Check a marketplace checkout before it is uploaded, and on every PR."""

import argparse
import hashlib
import json
from pathlib import Path
import re


PACKAGES = ("myteaim-brain", "myteaim-content")
CONNECTORS = {
    "myteaim-memory": {"type": "http", "url": "https://myteaim-memory-mcp.onrender.com/mcp"},
    "hunter": {"type": "http", "url": "https://mcp.hunter.io/mcp"},
}
INFRASTRUCTURE = {"README.md", ".github/workflows/validate.yml", "scripts/scan.py"}
PUBLIC_FILES = INFRASTRUCTURE | {".claude-plugin/marketplace.json"}
VOICEPRINT_INSTRUCTIONS = {
    "myteaim-brain/skills/voiceprint/references/voiceprint-format.md",
    "myteaim-content/agents/voiceprint-checker.md",
}
RELEASE_FILE = re.compile(
    r"(?:myteaim-brain|myteaim-content)/(?:\.claude-plugin/plugin\.json|"
    r"agents/[a-z][a-z0-9-]*\.md|skills/[a-z][a-z0-9-]*/(?:SKILL\.md|"
    r"references/[a-z][a-z0-9-]*\.(?:md|json)|scripts/[a-z][a-z0-9_]*\.py))"
)
PRIVATE_FILE = re.compile(
    r"(?:^|/)(?:.*[-_])?(?:avatars?|exemplars?|prospects?|contacts?|client-data|"
    r"memory-data|memory-export|writer-profiles?|voiceprints?)(?:[-_].*)?\.[^.]+$",
    re.IGNORECASE,
)
RESTRICTED_PHRASES = {
    "5ddebbc939d4649ba0f8ae0149e240a3632a398ef4fc6dcf20dea6e893a58236",
    "ea5d9500496cb729a7dac727d6de2a4cd3563244ae821ba346a1fe4c5b64df95",
    "716522a22c68035e2ff42dc172fa5828a76526c66b644b7fbc7405075ebca56d",
    "acebb38931a4c756a11e882378b6d63f38b583b587e8dc4757d66506dcd0b283",
}
SECRET = re.compile(
    r"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|"
    r"sk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|"
    r"AKIA[A-Z0-9]{16}|AIza[A-Za-z0-9_-]{35}|"
    r"eyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{12,}|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"(?im:^[ \t]*[\"']?(?:[\w.-]*[_.-])?"
    r"(?:api[_ -]?key|token|password|secret|client[_ -]?id)[\"']?"
    r"[ \t]*[:=][ \t]*(?:[\"'][A-Za-z0-9][^\"'\r\n]{3,}[\"']|"
    r"[A-Za-z0-9_+=/-]{8,}(?=[ \t]*$))))"
)
INTERNAL = re.compile(
    r"(?:linear[.]app/|\bM" r"YT-\d+\b|\btest[-_ ][ab]\b|"
    r"(?:https?://)?claude[.]ai/artifact/|/Users/|~/notes(?:/|\b)|"
    r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,})",
    re.IGNORECASE,
)
PERSONAL = re.compile(
    r"(?im)^#{1,6}\s*(?:voiceprint|writer profile|memory export|avatar)\s*:\s*(?!\s*\{)[^\s{]|"
    r'"(?:avatars|backlog|exemplars|contacts|prospects)"\s*:\s*\[\s*[^\s\]]|'
    r"(?im:^\s*\"(?:email|phone|full_name|given_name|family_name)\"\s*:\s*\"[^\s{<]\w)"
)


def restricted_phrase(value):
    words = re.findall(r"[a-z0-9]+", value.lower())
    return any(
        hashlib.sha256(" ".join(words[index:index + length]).encode()).hexdigest()
        in RESTRICTED_PHRASES
        for length in (1, 2)
        for index in range(len(words) - length + 1)
    )


def release_manifest(path):
    return json.loads(path.read_text(encoding="utf-8"))


def plugin_content(root):
    files = {path.relative_to(root).as_posix(): path.read_bytes() for path in root.rglob("*") if path.is_file()}
    manifest_path = ".claude-plugin/plugin.json"
    manifest = json.loads(files[manifest_path])
    version = tuple(map(int, manifest.pop("version").split(".")))
    files[manifest_path] = manifest
    return version, files


def check_versions(root, previous):
    findings = []
    for package in PACKAGES:
        if not (previous / package).exists():
            continue
        version, content = plugin_content(root / package)
        old_version, old_content = plugin_content(previous / package)
        if content != old_content and version <= old_version:
            findings.append(("changed plugin requires a higher version", package))
        if content == old_content and version != old_version:
            findings.append(("unchanged plugin must keep its version", package))
    return findings


def scan(root, bootstrap=False):
    findings = []
    files = set()
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if relative == ".git" or relative.startswith(".git/"):
            continue
        if path.is_symlink():
            findings.append(("symbolic link", relative))
            continue
        if path.is_dir():
            continue
        files.add(relative)
        if relative not in PUBLIC_FILES | {"myteaim-brain/.mcp.json"} and not RELEASE_FILE.fullmatch(relative):
            findings.append(("unexpected release path", relative))
        if PRIVATE_FILE.search(relative) and relative not in VOICEPRINT_INSTRUCTIONS:
            findings.append(("private data file", relative))
        if INTERNAL.search(relative) or restricted_phrase(relative):
            findings.append(("internal reference in path", relative))
        try:
            data = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            findings.append(("unreadable or binary file", relative))
            continue
        if "\x00" in data:
            findings.append(("binary file", relative))
        if SECRET.search(data):
            findings.append(("credential signature or literal", relative))
        if relative != "scripts/scan.py" and (INTERNAL.search(data) or restricted_phrase(data)):
            findings.append(("internal link, seat or address", relative))
        if relative != "scripts/scan.py" and PERSONAL.search(data):
            findings.append(("personal data record", relative))

    for path in sorted(INFRASTRUCTURE - files):
        findings.append(("missing validation infrastructure", path))
    if bootstrap:
        findings.extend(("unexpected bootstrap file", path) for path in sorted(files - INFRASTRUCTURE))
        return findings, len(files)

    catalog_path = ".claude-plugin/marketplace.json"
    try:
        catalog = release_manifest(root / catalog_path)
        actual = [(entry["name"], entry["source"]) for entry in catalog["plugins"]]
        expected = [(package, f"./{package}") for package in PACKAGES]
        if catalog["name"] != "myteaim-plugins" or actual != expected:
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError):
        findings.append(("invalid marketplace catalog", catalog_path))

    for package in PACKAGES:
        manifest_path = f"{package}/.claude-plugin/plugin.json"
        try:
            manifest = release_manifest(root / manifest_path)
            if (
                manifest["name"] != package
                or not re.fullmatch(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", manifest["version"])
                or "mcpServers" in manifest
            ):
                raise ValueError
        except (OSError, ValueError, KeyError, TypeError):
            findings.append(("invalid plugin manifest", manifest_path))
        skills = list((root / package / "skills").glob("*/SKILL.md"))
        if not skills:
            findings.append(("missing plugin skills", package))
        for skill in skills:
            prefix = f"---\nname: {skill.parent.name}\n"
            try:
                if skill.is_symlink() or not skill.read_text(encoding="utf-8").startswith(prefix):
                    raise ValueError
            except (OSError, ValueError):
                findings.append(("invalid skill manifest", skill.relative_to(root).as_posix()))
    connector_path = "myteaim-brain/.mcp.json"
    try:
        if release_manifest(root / connector_path) != {"mcpServers": CONNECTORS}:
            raise ValueError
    except (OSError, ValueError, TypeError):
        findings.append(("connector settings differ from the two approved URLs", connector_path))
    return findings, len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--bootstrap", action="store_true")
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    findings, count = scan(args.root, args.bootstrap)
    if not findings and args.previous:
        findings.extend(check_versions(args.root, args.previous))
    for category, path in findings:
        print(f"FAIL {category} ({path})")
    if findings:
        raise SystemExit(1)
    print(f"PASS {count} files checked, no findings")


if __name__ == "__main__":
    main()
