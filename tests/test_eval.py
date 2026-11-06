from utils.eval import exact_match, contains_all, score_rubric


def test_exact_match_identical():
    assert exact_match("hello", "hello") is True


def test_exact_match_case_insensitive():
    assert exact_match("Hello", "hello") is True


def test_exact_match_strips_whitespace():
    assert exact_match("  hello  ", "hello") is True


def test_exact_match_fails():
    assert exact_match("hello", "world") is False


def test_contains_all_passes():
    assert contains_all("The sky is blue and clear", ["sky", "blue"]) is True


def test_contains_all_fails_missing_keyword():
    assert contains_all("The sky is blue", ["sky", "red"]) is False


def test_contains_all_case_insensitive():
    assert contains_all("The Sky is Blue", ["sky", "blue"]) is True


def test_score_rubric_all_true():
    assert score_rubric({"a": True, "b": True}) == 1.0


def test_score_rubric_mixed():
    assert score_rubric({"a": True, "b": False}) == 0.5


def test_score_rubric_empty():
    assert score_rubric({}) == 0.0
