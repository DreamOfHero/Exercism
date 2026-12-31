"""Module to implement a school roster organized by grade."""


class School:
    def __init__(self):
        # Maps each grade number to the list of student names in that grade.
        self.register = {}
        # Outcome of every add_student() call, in order: True if added, False if rejected.
        self.addition_history = []

    def add_student(self, name, grade):
        # A student can be enrolled only once in the whole school,
        # so the check covers every grade, not just the requested one.
        if self.search_student(name):
            self.addition_history.append(False)
            return
        # Create the grade only when a student is actually added,
        # so rejected duplicates never leave empty grades behind.
        if grade not in self.register:
            self.register[grade] = []
        self.register[grade].append(name)
        # Keep each grade sorted alphabetically at insertion time.
        self.register[grade].sort()
        self.addition_history.append(True)

    def search_student(self, student_name):
        # Look for the student in every grade.
        for students in self.register.values():
            if student_name in students:
                return True
        return False

    def roster(self):
        # Sorting the keys compares grade numbers as integers (2 comes before 10).
        # Students within each grade are already sorted by add_student().
        student_roster = []
        for grade in sorted(self.register):
            student_roster.extend(self.register[grade])
        return student_roster

    def grade(self, grade_number):
        # An unknown grade has no students.
        if grade_number not in self.register:
            return []
        # Return a copy so the caller cannot modify the internal list.
        return self.register[grade_number].copy()

    def added(self):
        # Returns the internal history list itself, not a copy.
        return self.addition_history.copy()