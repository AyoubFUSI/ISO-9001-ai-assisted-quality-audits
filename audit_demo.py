"""Replay one synthetic internal-audit workflow from JSON inputs."""

import argparse
import json
from pathlib import Path
import sys


def text_field(value):
    return isinstance(value, str) and bool(value.strip())


def validate_draft(packet, draft):
    if not isinstance(draft, dict) or set(draft) != {
        "batch_id", "observation", "references"
    }:
        return ["Draft must contain exactly batch_id, observation and references."]

    errors = []
    if draft["batch_id"] != packet["batch_id"]:
        errors.append("Draft batch does not match the evidence packet.")
    if not text_field(draft["observation"]):
        errors.append("Observation must be a non-empty string.")

    references = draft["references"]
    if not isinstance(references, list) or not all(map(text_field, references)):
        return errors + ["References must be a list of non-empty strings."]
    if len(references) != len(set(references)):
        errors.append("Duplicate references.")

    catalog = packet["sources"]
    for ref in references:
        if ref not in catalog:
            errors.append(f"Unknown reference: {ref}")
        elif ref not in packet["allowed_references"]:
            errors.append(f"Reference is outside the batch evidence packet: {ref}")

    for role, required_ref in packet["required_references"].items():
        if required_ref not in references:
            errors.append(f"Missing applicable {role} reference: {required_ref}")
    return errors


def evaluate(packet, draft):
    errors = validate_draft(packet, draft)
    if errors:
        return {"status": "BLOCKED", "reasons": errors}
    return {"status": "AWAITING_REVIEW"}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    args = parser.parse_args()
    packet_path = Path(__file__).with_name("examples") / "packet.json"
    try:
        packet = load_json(packet_path)
        draft = load_json(args.draft)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    result = evaluate(packet, draft)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "AWAITING_REVIEW" else 1


if __name__ == "__main__":
    sys.exit(main())
