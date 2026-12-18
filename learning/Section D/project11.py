import numpy as np

results = {}

results['B'] = [72, 76, 81]
results['C'] = [85, 74, 76]
results['D'] = [74, 75, 82]

paper_b = np.array(results['B'])
paper_c = np.array(results['C'])
paper_d = np.array(results['D'])

print(paper_b)
print(paper_c)
print(paper_d)
print(paper_c[1])
print(paper_d[0:2])
