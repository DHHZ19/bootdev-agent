
import unittest

from functions.run_python_file import run_python_file


class TestTools(unittest.TestCase):
    def test_run_caculator_main_file(self) -> None:
        res = run_python_file("calculator", "main.py")
        print(res)

    def test_run_caculator_main_with_params(self) -> None:
        res = run_python_file("calculator", "main.py", ["3 + 5"])
        print(res)

    def test_run_caculator_tests(self) -> None:
        res = run_python_file("calculator", "tests.py")
        print(res)

    def test_run_outside_of_allowed_dir(self) -> None:
        res = run_python_file("calculator", "../main.py")
        print(res)

    def test_run_nonexistent_file(self) -> None:
        res = run_python_file("calculator", "nonexistent.py")
        print(res)

    def test_run_lorem_txt_file(self) -> None:
        res = run_python_file("calculator", "lorem.txt")
        print(res)
if __name__ == "__main__":
    unittest.main()
