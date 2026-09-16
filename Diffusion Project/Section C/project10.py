results = {
    'B': [72, 76, 81],
    'C': [85, 74, 76],
    'D': [74, 75, 82]
}

for paper, scores in results.items():
    total = 0
    for score in scores:
        total = total + score
    mean = total / len(scores)
    print(f"Paper {paper}: {scores}, Mean: {mean}")