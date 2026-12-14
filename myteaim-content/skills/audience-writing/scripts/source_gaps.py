"""Rank a writer's story gaps from source metadata and track offered questions."""

from collections import Counter
from datetime import date
import json
import sys


def empty_state():
    return {"skips": [], "question": None, "last_nudge_on": None}


def gap_key(item):
    return item["claim_id"], item["kind"], item["problem"]


def source_keys(sources):
    return {
        (tag["claim_id"], tag["kind"], source["reader_problem"])
        for source in sources for tag in source["tags"]
    }


def eligible_gaps(state, targets, sources):
    covered = source_keys(sources)
    skips = Counter(gap_key(skip) for skip in state["skips"])
    retired_claims = {key[0] for key, count in skips.items() if count >= 2}
    available = [
        target for target in targets
        if gap_key(target) not in covered and target["claim_id"] not in retired_claims
    ]
    # Each unmatched target is one piece the writer still needs for that kind.
    shortfall = Counter(target["kind"] for target in available)
    return sorted(available, key=lambda target: (
        target["offer_order"], -shortfall[target["kind"]], -target["landing"],
        gap_key(target),
    ))


def ask(state, targets, sources, on, channel, question_id):
    date.fromisoformat(on)
    if channel not in {"daily", "recording"}:
        raise ValueError("Invalid channel")
    if state["last_nudge_on"] and on < state["last_nudge_on"]:
        raise ValueError("Local date is older than the last nudge")
    if channel == "daily" and state["last_nudge_on"] == on:
        return state, None
    if len({gap_key(target) for target in targets}) != len(targets):
        raise ValueError("Duplicate target")
    available = eligible_gaps(state, targets, sources)
    if not available:
        return state, None

    target = available[0]
    current = state["question"]
    if current and current["on"] == on and gap_key(current) == gap_key(target):
        question = current
    else:
        if any(entry["id"] == question_id for entry in state["skips"]):
            raise ValueError("Question ID already used")
        question = {
            "id": question_id, "on": on, "claim_id": target["claim_id"],
            "kind": target["kind"], "problem": target["problem"],
        }
    updated = {**state, "question": question}
    if channel == "daily":
        updated["last_nudge_on"] = on
    return updated, question


def skip(state, sources, question_id):
    if any(entry["id"] == question_id for entry in state["skips"]):
        return state
    question = state["question"]
    if not question or question["id"] != question_id:
        raise ValueError("This is not the current question")
    skipped = state["skips"]
    if gap_key(question) not in source_keys(sources):
        skipped = [*skipped, question]
    return {**state, "question": None, "skips": skipped}


def main():
    try:
        payload = json.load(sys.stdin)
        state = payload["state"] if payload["state"] is not None else empty_state()
        action = payload["action"]
        question = None
        if action == "ask":
            state, question = ask(
                state, payload["targets"], payload["sources"], payload["on"],
                payload["channel"], payload["question_id"],
            )
        elif action == "skip":
            state = skip(state, payload["sources"], payload["question_id"])
        else:
            raise ValueError("Invalid action")
        print(json.dumps({"state": state, "question": question}, ensure_ascii=False))
        return 0
    except (ValueError, KeyError, TypeError, AttributeError):
        print(json.dumps({"error": "invalid_story_question_state"}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
