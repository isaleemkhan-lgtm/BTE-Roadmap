import math

scores = [73, 77, 82]

total = 0
for score in scores:
    total = total + score
mean = total / len(scores)

highest = scores[0]
lowest = scores[0]
for score in scores:
    if score > highest:
        highest = score
    if score < lowest:
        lowest = score

squared_diffs = []
for score in scores:
    diff = score - mean
    squared_diffs.append(diff**2)
variance = sum(squared_diffs) / len(squared_diffs)
std = math.sqrt(variance)

print(f"Mean: {mean}, Max: {highest}, Min: {lowest}, Std Dev: {std}")
    