my_score_b = 76.02
cohort_mean_b = 67.72
cohort_sd_b = 11.43

diff_b = my_score_b - cohort_mean_b
z_b = diff_b / cohort_sd_b

my_score_c = 74.17
cohort_mean_c = 69.51
cohort_sd_c = 10.71

diff_c = my_score_c - cohort_mean_c
z_c = diff_c / cohort_sd_c

print(f"Paper B: {diff_b:.2f} points above the mean, z-score = {z_b:.2f}")
print(f"Paper C: {diff_c:.2f} points above the mean, z-score = {z_c:.2f}")
