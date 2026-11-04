import numpy as np

results = {}

results['B'] = [72, 76, 81]
results['C'] = [85, 74, 76]
results['D'] = [74, 75, 82]

paper_b = np.array(results['B'])
paper_c = np.array(results['C'])
paper_d = np.array(results['D'])

z_score_B = (paper_b - np.mean(paper_b)) / np.std(paper_b)
z_score_C = (paper_c - np.mean(paper_c)) / np.std(paper_c)
z_score_D = (paper_d - np.mean(paper_d)) / np.std(paper_d)

print(np.mean(paper_b))
print(np.mean(paper_c))
print(np.mean(paper_d))

print(np.std(paper_b))
print(np.std(paper_c))
print(np.std(paper_d))

print(z_score_B)
print(z_score_C)
print(z_score_D)

print(np.mean(z_score_B))