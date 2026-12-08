from functions import write_file

import unittest


class TestTools(unittest.TestCase):
    def test_lorem_ipsum_write_file(self) -> None:
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(result)

    def test_create_and_write_file(self) -> None:
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(result)

    def test_unallowed_write_file(self) -> None:
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(result)


if __name__ == "__main__":
    unittest.main()
