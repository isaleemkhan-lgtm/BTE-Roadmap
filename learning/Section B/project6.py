def get_grade_band(score):
    if score >= 70:
        return "Distinction"
    elif score >= 60:
        return "Merit"
    elif score >= 50:
        return "Pass"
    else:
        return "Fail"
print(get_grade_band(90))
print(get_grade_band(65))
print(get_grade_band(52))
print(get_grade_band(20))
print(get_grade_band(78))
print(get_grade_band(78))
