import unittest

from functions.get_file_content import get_file_content


class TestTools(unittest.TestCase):
    def test_print_content_of_lorem_file(self) -> None:
        result = get_file_content("calculator", "lorem.txt")
        print(f"lorem.txt length: {len(result)}")
        print(f"lorem.txt truncated: {'truncated' in result}")
        # self.assertEqual(result, 'Success: "." is within the working directory')

    def test_print_content_of_main_file(self) -> None:
        result = get_file_content("calculator", "main.py")
        print(result)
        # self.assertEqual(result, 'Success: "." is within the working directory')
    def test_print_content_of_calculator_file(self) -> None:
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)
        # self.assertEqual(result, 'Success: "." is within the working directory')
    def test_print_content_of_bin_cat_file(self) -> None:
        result = get_file_content("calculator", "/bin/cat")
        print(result)

    def test_print_content_of_non_existent_file(self) -> None:
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)
        # print(f"pkg/does_not_exist.py truncated: {'truncated' in result}")
if __name__ == "__main__":
    unittest.main()
