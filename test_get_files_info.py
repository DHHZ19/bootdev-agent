import unittest

from functions.get_file_info import get_files_info


class TestTools(unittest.TestCase):
    def test_realtive_path(self) -> None:
        result = get_files_info("calculator", ".")
        print("Result for current directory:")
        print(result)
        # self.assertEqual(result, 'Success: "." is within the working directory')

    def test_incorrect_pkg_directory(self) -> None:
        result = get_files_info("calculator", "pkg")
        print("Result for pkg directory:")
        print(result)
        # self.assertEqual(result, 'Error: Cannot list "/bin" as it is outside the permitted working directory')

    def test_correct_file_main(self) -> None:
        result = get_files_info("calculator", "/bin")
        print("Result for /bin directory:")
        print(result)
    #     self.assertEqual(result, 'Error: "main.py" is not a directory')

    def test_incorrect_upper_path(self) -> None:
        result = get_files_info("calculator", "../")
        print("Result for ../ directory:")
        print(result)
        # self.assertEqual(result, 'Error: Cannot list "../" as it is outside the permitted working directory')


if __name__ == "__main__":
    unittest.main()
