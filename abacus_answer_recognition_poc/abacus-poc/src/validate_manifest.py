import json
import sys
from pathlib import Path

VALID_QUALITIES = {"clear", "blurry", "occluded", "blank", "unreadable"}
REQUIRED_KEYS = {"image_id", "correct_answer", "written_answer", "quality"}


def validate_records(records: list[dict]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()

    if not isinstance(records, list) or len(records) == 0:
        return ["Manifest must be a non-empty JSON list."]

    for idx, rec in enumerate(records):
        if not isinstance(rec, dict):
            errors.append(f"Row {idx}: record must be an object.")
            continue

        missing = REQUIRED_KEYS - set(rec.keys())
        if missing:
            errors.append(f"Row {idx}: missing required fields {sorted(missing)}.")
            continue

        img_id = rec["image_id"]
        if not isinstance(img_id, str) or not img_id.strip():
            errors.append(f"Row {idx}: image_id must be a non-empty string.")
        elif img_id in seen_ids:
            errors.append(f"Row {idx}: duplicate image_id '{img_id}'.")
        else:
            seen_ids.add(img_id)

        if not isinstance(rec["correct_answer"], str) or not rec["correct_answer"].strip():
            errors.append(f"Row {idx}: correct_answer must be a non-empty string.")

        written = rec["written_answer"]
        if written is not None and not isinstance(written, str):
            errors.append(f"Row {idx}: written_answer must be a string or null.")

        quality = rec["quality"]
        if quality not in VALID_QUALITIES:
            errors.append(f"Row {idx}: invalid quality '{quality}'.")

    return errors


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "manifest.json")
    if not path.exists():
        print(f"ERROR: manifest not found at {path}", file=sys.stderr)
        return 1

    data = json.loads(path.read_text(encoding="utf-8"))
    errors = validate_records(data)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: {len(data)} manifest record(s) valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
