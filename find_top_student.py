def find_top_student(student_dict):
    top_student = None
    highest_score = float("-inf")

    for name, score in student_dict.items():
        if score > highest_score:
            highest_score = score
            top_student = name

    return top_student, highest_score


students = {
    "Swabiratu": 65,
    "Marylyn": 87,
    "Saif": 70,
    "Grace": 92,
    "Boatemaa": 70,
    "Waris": 68,
    "Desmond": 50,
    "Araba": 70
}

print(find_top_student(students))



