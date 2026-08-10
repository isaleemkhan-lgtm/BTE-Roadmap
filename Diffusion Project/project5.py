scores = [33, 74, 88, 57, 99, 18, 21]
i=0
while i < len(scores):
    score = scores[i]
    if score >= 50:
        print(f"{score}: Pass")
    else:
        print(f"{score}: Fail")
    i=i+1