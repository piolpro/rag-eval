import json


def recall_at_k(relevant, retrieved, k):
    if k <= 0:
        raise ValueError("k must be positive")
    relevant = set(relevant)
    if not relevant:
        return 0.0
    return len(relevant & set(retrieved[:k])) / len(relevant)


def reciprocal_rank(relevant, retrieved):
    relevant = set(relevant)
    for index, item in enumerate(retrieved, 1):
        if item in relevant:
            return 1.0 / index
    return 0.0


def citation_coverage(answer_citations, retrieved):
    if not answer_citations:
        return 0.0
    return len(set(answer_citations) & set(retrieved)) / len(set(answer_citations))


def load_cases(path):
    cases = []
    with open(path, encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if line.strip():
                case = json.loads(line)
                case.setdefault("id", "case-{}".format(line_number))
                cases.append(case)
    return cases


def evaluate_case(case, k=5):
    relevant = case.get("relevant", [])
    retrieved = case.get("retrieved", [])
    citations = case.get("answer_citations", [])
    return {
        "id": case.get("id"),
        "recall_at_k": recall_at_k(relevant, retrieved, k),
        "reciprocal_rank": reciprocal_rank(relevant, retrieved),
        "citation_coverage": citation_coverage(citations, retrieved) if citations else None,
        "relevant_count": len(relevant),
        "retrieved_count": len(retrieved),
    }


def evaluate(cases, k=5):
    rows = [evaluate_case(case, k) for case in cases]
    total = len(rows) or 1
    citation_rows = [x for x in rows if x["citation_coverage"] is not None]
    return {
        "k": k,
        "total": len(rows),
        "mean_recall_at_k": sum(x["recall_at_k"] for x in rows) / total,
        "mrr": sum(x["reciprocal_rank"] for x in rows) / total,
        "mean_citation_coverage": sum(x["citation_coverage"] for x in citation_rows) / len(citation_rows) if citation_rows else None,
        "cases": rows,
    }


def compare_reports(before, after):
    if before.get("k") != after.get("k"):
        raise ValueError("reports use different k values; rerun with the same cutoff")
    before_cases = {x["id"]: x for x in before.get("cases", [])}
    after_cases = {x["id"]: x for x in after.get("cases", [])}
    regressions = []
    for case_id in sorted(before_cases.keys() & after_cases.keys()):
        old = before_cases[case_id]["recall_at_k"]
        new = after_cases[case_id]["recall_at_k"]
        if new < old:
            regressions.append({"id": case_id, "before": old, "after": new})
    return {"before_mrr": before.get("mrr", 0), "after_mrr": after.get("mrr", 0), "regressions": regressions,
            "missing_cases": sorted(before_cases.keys() - after_cases.keys()),
            "new_cases": sorted(after_cases.keys() - before_cases.keys())}
