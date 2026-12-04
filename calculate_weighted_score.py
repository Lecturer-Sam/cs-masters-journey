def calculate_weighted_score(sba_score, exam_score, sba_weight=0.4, exam_weight=0.6):
    """
    Computes a pupil's final score using GES-style weighting.
    """
    return (sba_score * sba_weight) + (exam_score * exam_weight)

def assign_grade(final_score):
    """
    Assigns a simple proficiency remark based on the final score.
    """
    if final_score >= 80:
        return "High Proficiency (A)"
    elif final_score >= 65:
        return "Proficiency (B)"
    elif final_score >= 50:
        return "Approaching Proficiency (C)"
    else:
        return "Needs Support (D)"

# Example: Kwame's Computing scores
kwame_final = calculate_weighted_score(80, 70)
kwame_grade = assign_grade(kwame_final)

print(f"Kwame's Final Score: {kwame_final:.2f} -> {kwame_grade}")