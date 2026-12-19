from src.validate_manifest import validate_records


def test_valid_manifest():
    records = [
        {
            "image_id": "img_1",
            "correct_answer": "4",
            "written_answer": "4",
            "quality": "clear",
        }
    ]
    assert validate_records(records) == []


def test_missing_field_fails():
    records = [{"image_id": "img_1", "correct_answer": "4", "quality": "clear"}]
    errors = validate_records(records)
    assert any("written_answer" in e for e in errors)


def test_invalid_quality_fails():
    records = [
        {
            "image_id": "img_1",
            "correct_answer": "4",
            "written_answer": "4",
            "quality": "unknown",
        }
    ]
    errors = validate_records(records)
    assert any("quality" in e for e in errors)
