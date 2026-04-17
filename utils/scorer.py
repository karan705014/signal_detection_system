def calculate_score(matches):
    base_score = 30
    score = base_score + (len(matches) * 20)

    return min(score, 100)
