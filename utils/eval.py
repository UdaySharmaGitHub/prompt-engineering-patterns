from __future__ import annotations


def exact_match(prediction: str, reference: str) -> bool:
    return prediction.strip().lower() == reference.strip().lower()


def contains_all(prediction: str, keywords: list[str]) -> bool:
    pred_lower = prediction.lower()
    return all(kw.lower() in pred_lower for kw in keywords)


def score_rubric(rubric: dict[str, bool]) -> float:
    """Return the fraction of rubric criteria that are True."""
    if not rubric:
        return 0.0
    return sum(rubric.values()) / len(rubric)
