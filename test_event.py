
import unittest
from event import register_student

class TestEventRegistration(unittest.TestCase):

    def test_successful_registration(self):
        result = register_student("Hansika", 10)
        self.assertEqual(result, "Hansika registered successfully")

    def test_registration_when_no_seats(self):
        result = register_student("Hansika", 0)
        self.assertEqual(result, "Registration failed: No seats available")

if __name__ == "__main__":
    unittest.main()
