def basic_feedback(score):
    if score >= 4:
        return "Excellent answer"
    elif score == 3:
        return "Good answer, add more examples"
    else:
        return "Needs improvement in clarity"
