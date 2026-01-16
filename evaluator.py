def rule_score(answer):
    score = 0
    keywords = ["example", "experience", "project", "learn", "skill"]

    for k in keywords:
        if k in answer.lower():
            score += 1

    if len(answer.split()) > 25:
        score += 2

    return min(score, 5)
