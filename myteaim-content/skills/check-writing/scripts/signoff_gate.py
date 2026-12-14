"""Validate a review for one precise draft without emitting the draft or evidence text."""

import argparse
import hashlib
import json
import re
import sys
import unicodedata


CHECKS = {
    "source": ("Writer's own source", {"no_first_person_basis"}),
    "claim": ("One claim and its ID", {"claim_mismatch", "multiple_claims", "claim_id_mismatch"}),
    "useful": ("Useful without us", {"no_usable_takeaway"}),
    "distinctive": ("Distinctive to the writer", {"generic"}),
    "never": ("Voiceprint Never list", {"never_violation"}),
}
QUOTE_VARIANTS = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "…": "..."})


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def valid_packet(packet):
    if not isinstance(packet, dict) or set(packet) != {
        "draft_lines", "draft_claim_id", "claim", "source_lines", "never"
    }:
        return False
    claim = packet["claim"]
    if not isinstance(claim, dict) or set(claim) != {"id", "text"} or not all(map(nonempty, claim.values())):
        return False
    if packet["draft_claim_id"] is not None and not isinstance(packet["draft_claim_id"], str):
        return False
    drafts, sources, never = (packet[key] for key in ("draft_lines", "source_lines", "never"))
    if not all(isinstance(lines, list) for lines in (drafts, sources, never)):
        return False
    if not all(isinstance(line, str) and "\n" not in line and "\r" not in line for line in drafts + sources):
        return False
    return any(map(nonempty, drafts)) and bool(sources) and all(map(nonempty, sources + never))


def packet_id(packet):
    canonical = json.dumps(packet, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def normalized_quote(text):
    return " ".join(unicodedata.normalize("NFC", text).translate(QUOTE_VARIANTS).split())


def evidence_line(evidence, packet):
    if not isinstance(evidence, dict) or set(evidence) != {"line", "quote"}:
        return None
    line = evidence["line"]
    match = re.fullmatch(r"([DS])([1-9][0-9]{0,5})", line) if isinstance(line, str) else None
    if not match:
        return None
    lines = packet["draft_lines" if match[1] == "D" else "source_lines"]
    index = int(match[2]) - 1
    quote = evidence["quote"]
    if index < len(lines) and nonempty(lines[index]) and isinstance(quote, str) and (
        normalized_quote(quote) == normalized_quote(lines[index])
    ):
        return line
    return None


def held(reason):
    return {"decision": "held", "reason": reason, "checks": []}


def decide(packet, report):
    if not valid_packet(packet):
        return held("missing_or_invalid_packet")
    if not isinstance(report, dict) or set(report) != {"packet_id", "checks"}:
        return held("checker_report_unavailable")
    if report["packet_id"] != packet_id(packet):
        return held("checker_reviewed_a_different_version")
    checks = report["checks"]
    if not isinstance(checks, list) or len(checks) != len(CHECKS):
        return held("checker_report_incomplete")
    if not all(isinstance(item, dict) and isinstance(item.get("id"), str) for item in checks):
        return held("checker_report_incomplete")
    by_id = {item["id"]: item for item in checks}
    if set(by_id) != set(CHECKS):
        return held("checker_report_incomplete")

    findings = []
    for check_id, (name, reasons) in CHECKS.items():
        item = by_id[check_id]
        line = evidence_line(item.get("evidence"), packet)
        finding = {"name": name, "status": "fail", "line": line}
        if set(item) == {"id", "status", "evidence"} and item["status"] == "pass":
            if not line or not line.startswith("S" if check_id == "source" else "D"):
                finding["reason"] = "missing_or_unmatched_evidence"
            elif check_id == "claim" and packet["draft_claim_id"] != packet["claim"]["id"]:
                finding["reason"] = "claim_id_mismatch"
            else:
                finding["status"] = "pass"
        else:
            reason = item.get("reason")
            is_refusal = set(item) == {"id", "status", "evidence", "reason"} and item["status"] == "fail"
            finding["reason"] = reason if is_refusal and isinstance(reason, str) and reason in reasons else "invalid_finding"
        findings.append(finding)

    passed = all(finding["status"] == "pass" for finding in findings)
    return {"decision": "ready_for_signoff" if passed else "held", "checks": findings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("prepare", "decide"))
    args = parser.parse_args()
    try:
        data = json.load(sys.stdin)
        if args.step == "prepare":
            result = {"packet_id": packet_id(data)} if valid_packet(data) else held("missing_or_invalid_packet")
        elif isinstance(data, dict) and set(data) == {"packet", "report"}:
            result = decide(data["packet"], data["report"])
        else:
            result = held("checker_report_unavailable")
    except (ValueError, UnicodeError):
        result = held("invalid_json")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
