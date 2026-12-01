
import unittest
from Student import Student


class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student(
            2005, "Laureen", 21, "CIS"
        )

    def test_student_id(self):
        self.assertEqual(self.student.studentID, 2005)

    def test_student_name(self):
        self.assertEqual(self.student.name, "Laureen")

    def test_student_age(self):
        self.assertEqual(self.student.age, 21)

    def test_student_course(self):
        self.assertEqual(self.student.course, "CIS")


if __name__ == "__main__":
    unittest.main()
