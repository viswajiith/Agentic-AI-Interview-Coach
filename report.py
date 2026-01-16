def generate_report(memory):
    summary = {}

    for record in memory.records:
        cat = record["category"]
        summary.setdefault(cat, []).append(record["score"])

    final_scores = {}
    for cat, scores in summary.items():
        final_scores[cat] = round(sum(scores) / len(scores), 2)

    overall = round(sum(final_scores.values()) / len(final_scores), 2)

    return final_scores, overall
