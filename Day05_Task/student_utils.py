"""
Student utilities module.
"""


class Student:
    """Store student details and calculate marks statistics."""

    def __init__(self, name: str, roll_number: int):
        self.name = name
        self.roll_number = roll_number
        self.marks: list[float] = []

    def add_marks(self, score: float) -> None:
        """Add marks to the student's list."""
        self.marks.append(score)

    def average_marks(self) -> float:
        """Return average marks."""
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def highest_marks(self) -> float:
        """Return highest marks."""
        if not self.marks:
            return 0.0
        return max(self.marks)

    def lowest_marks(self) -> float:
        """Return lowest marks."""
        if not self.marks:
            return 0.0
        return min(self.marks)
