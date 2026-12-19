# Abacus Answer Recognition PoC (Buds Level-1)

Reproducible proof-of-concept repository to test whether handwritten/staged answers for a small academic-approved Abacus topic can be reliably recognized and validated against Amisha's answer schema.

## Scope Summary
- **Topic (Draft — Pending Academic Approval):** Abacus Buds Level-1 (Class 2 & Class 3) — Bead counting & number recognition from staged worksheet/flashcard images (no full course, app, or AI tutor).
- **Privacy Rule:** No identifiable photos of children. Use only staged/de-identified samples.

## Repository Structure
- `manifest.json` — Dataset manifest conforming to the agreed answer schema.
- `schema.json` — JSON Schema for Amisha's label fields (`image_id`, `correct_answer`, `written_answer`, `quality`).
- `src/validate_manifest.py` — Validates manifest entries, required fields, quality enums, and sample file presence.
- `tests/test_validate_manifest.py` — Unit tests for validation logic.
- `samples/staged/` — Place staged, de-identified sample images here (do not commit PII).

## Quickstart
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 src/validate_manifest.py manifest.json
pytest -q
```
