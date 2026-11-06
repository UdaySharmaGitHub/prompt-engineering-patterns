from __future__ import annotations


class SimpleRetriever:
    """Minimal overlap-based retriever for RAG notebook examples.

    Not production-grade — designed to be dependency-free and readable.
    """

    def __init__(self) -> None:
        self._docs: list[str] = []

    def add(self, docs: list[str]) -> None:
        self._docs.extend(docs)

    def query(self, query: str, k: int = 3) -> list[str]:
        if not self._docs:
            return []
        q_tokens = set(query.lower().split())
        scored = sorted(
            self._docs,
            key=lambda doc: self._overlap(q_tokens, doc),
            reverse=True,
        )
        return scored[:k]

    @staticmethod
    def _overlap(q_tokens: set[str], doc: str) -> float:
        tokens = doc.lower().split()
        if not tokens:
            return 0.0
        return sum(1 for t in tokens if t in q_tokens) / len(tokens)
