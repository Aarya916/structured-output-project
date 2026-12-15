import unittest
from pydantic import ValidationError
from schema import StudentData


class TestStudentData(unittest.TestCase):

    # Test 1: Valid student data should be accepted
    def test_valid_student_data(self):
        student = StudentData(
            name="Rahul",
            degree="Computer Engineering",
            skills=["Python", "Java", "SQL"],
            experience_years=2
        )

        self.assertEqual(student.name, "Rahul")
        self.assertEqual(student.experience_years, 2)

    # Test 2: Incorrect data type should be rejected
    def test_invalid_experience_type(self):
        with self.assertRaises(ValidationError):
            StudentData(
                name="Rahul",
                degree="Computer Engineering",
                skills=["Python"],
                experience_years="two"
            )

    # Test 3: Additional fields should be rejected
    def test_extra_field_rejected(self):
        with self.assertRaises(ValidationError):
            StudentData(
                name="Rahul",
                degree="Computer Engineering",
                skills=["Python"],
                experience_years=2,
                age=21
            )

    # Test 4: Negative experience should be rejected
    def test_negative_experience(self):
        with self.assertRaises(ValidationError):
            StudentData(
                name="Rahul",
                degree="Computer Engineering",
                skills=["Python"],
                experience_years=-2
            )


if __name__ == "__main__":
    unittest.main()