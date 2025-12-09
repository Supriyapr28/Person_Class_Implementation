import unittest
from person import Person

class TestPerson(unittest.TestCase):
    def test_one_arg_sets_name_only(self):
        p = Person("Alice")
        self.assertEqual(p.name, "Alice")

    def test_two_args_set_name_and_age(self):
        p = Person("Bob", 30)
        self.assertEqual(p.name, "Bob")
        self.assertEqual(p.age, 30)

    def test_more_than_two_args_raises(self):
        with self.assertRaises(IndexError):
            Person("Bob", 30, "extra")

if __name__ == "__main__":
    unittest.main()
