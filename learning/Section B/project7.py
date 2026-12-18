def get_grade_band(score):
    if score >= 70:
        return "Distinction"
    elif score >= 60:
        return "Merit"
    elif score >= 50:
        return "Pass"
    else:
        return "Fail"
scores = [86, 74, 78]
for score in scores:
    band = get_grade_band(score)
    print(f"{score} : {band}")

    