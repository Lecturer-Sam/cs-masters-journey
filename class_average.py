
def class_average(scores):
    """
    Returns the average score of a class.
    """
    if len(scores) == 0:
        return 0  # Avoid division by zero

    total = sum(scores)
    return total / len(scores)