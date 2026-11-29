"""Utility functions used by the grade report demo."""


def calculate_average(scores):
    """Return the arithmetic mean of a non-empty list of scores."""
    if not scores:
        raise ValueError("scores must not be empty")
    return sum(scores) / len(scores)


def grade_for(average):
    """Map a numeric average to a letter grade."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def build_report(name, scores):
    """Build a plain-text grade report for one student."""
    average = calculate_average(scores)
    score_text = ", ".join(str(score) for score in scores)
    return "\n".join([
        "Student : {}".format(name),
        "Scores  : {}".format(score_text),
        "Average : {:.2f}".format(average),
        "Highest : {:.2f}".format(max(scores)),
        "Grade   : {}".format(grade_for(average)),
    ])
