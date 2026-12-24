"""Tests for student_utils module."""

import pytest

from student_utils import Student


def test_student_details():
    student = Student("Asha", 101)
    assert student.name == "Asha"
    assert student.roll_number == 101


def test_add_marks():
    student = Student("Asha", 101)
    student.add_marks(85)
    student.add_marks(90)
    assert student.marks == [85, 90]


def test_average_marks():
    student = Student("Asha", 101)
    student.add_marks(85)
    student.add_marks(90)
    student.add_marks(78)
    assert student.average_marks() == pytest.approx(253 / 3)


def test_average_empty():
    student = Student("Asha", 101)
    assert student.average_marks() == 0.0


def test_highest_marks():
    student = Student("Shyam", 102)
    student.add_marks(92)
    student.add_marks(88)
    assert student.highest_marks() == 92


def test_highest_empty():
    student = Student("Shyam", 102)
    assert student.highest_marks() == 0.0


def test_lowest_marks():
    student = Student("Ravi", 103)
    student.add_marks(75)
    student.add_marks(80)
    assert student.lowest_marks() == 75


def test_lowest_empty():
    student = Student("Ravi", 103)
    assert student.lowest_marks() == 0.0
