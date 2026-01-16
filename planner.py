def strategy(avg_score):
    if avg_score < 2.5:
        return "SUPPORT MODE (Easy questions + hints)"
    elif avg_score < 4:
        return "NORMAL MODE"
    else:
        return "CHALLENGE MODE (Hard questions)"
