"""Compute a student's GPA from courses.csv."""
import csv

from grading import GRADE_POINTS, credits_from_code


def load(path="courses.csv"):
    with open(path, newline="") as f:
        return [(row["code"], row["grade"]) for row in csv.DictReader(f)]


def gpa(records):
    points = sum(GRADE_POINTS[grade] * credits_from_code(code) for code, grade in records)
    credits = sum(credits_from_code(code) for code, _ in records)
    return round(points / credits, 2)


if __name__ == "__main__":
    print("GPA:", gpa(load()))
