POINTS = {"Correct": 1, "Partly correct": 0.5, "Incorrect": 0}


def build_report(total, feedback):
    """Summarise graded answers. No AI call, so nothing new can be invented."""
    results = [result for _, result in feedback.values()]
    score = None
    if results:
        score = round(100 * sum(POINTS[r.verdict] for r in results) / len(results))
    return {
        "answered": len(results),
        "total": total,
        "score": score,
        "strengths": [f"{r.topic}: {p.point}" for r in results for p in r.correct],
        "improve": [f"{r.topic}: {m}" for r in results for m in r.missing],
        "revise": list(dict.fromkeys(r.topic for r in results if r.verdict != "Correct")),
    }