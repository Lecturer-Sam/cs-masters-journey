
def count_pass_fail(student_dict, pass_mark=50):
    passed = 0
    failed = 0

    for name, score in student_dict.items():
        if score >= pass_mark:
            passed += 1
        else:
            failed += 1

    return passed, failed

students = {
    "Swabiratu": 65,
    "Marylyn": 87,
    "Saif": 70,
    "Grace": 92,
    "Boatemaa": 70,
    "Waris": 68,
    "Desmond": 45,
    "Araba": 70
}

passed, failed = count_pass_fail(students)

print(f"Passed: {passed}")
print(f"Failed: {failed}")
