from utils.retriever import SimpleRetriever


def test_query_returns_top_k():
    r = SimpleRetriever()
    r.add(["the cat sat on the mat", "the dog ran in the park", "birds fly in the sky"])
    results = r.query("cat mat", k=2)
    assert len(results) == 2


def test_most_relevant_doc_is_first():
    r = SimpleRetriever()
    r.add(["the cat sat on the mat", "the dog ran in the park"])
    results = r.query("cat mat", k=1)
    assert "cat" in results[0]


def test_empty_retriever_returns_empty_list():
    r = SimpleRetriever()
    assert r.query("anything") == []


def test_add_extends_corpus():
    r = SimpleRetriever()
    r.add(["doc one"])
    r.add(["doc two"])
    assert len(r.query("doc", k=10)) == 2
