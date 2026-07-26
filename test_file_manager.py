import os
import pytest
from file_manager import FileManager


@pytest.fixture
def file_manager():
    manager = FileManager()

    # Setup
    yield manager

    # Cleanup (runs after every test)
    if os.path.exists("test_file.txt"):
        os.remove("test_file.txt")


def test_create_file(file_manager):
    file_manager.create_file("test_file.txt", "Hello")
    assert file_manager.file_exists("test_file.txt")


def test_create_empty_file(file_manager):
    file_manager.create_file("test_file.txt", "")

    assert file_manager.file_exists("test_file.txt")

import pytest



def test_read_file(file_manager):
    file_manager.create_file("test_file.txt", "Hello World")

    result = file_manager.read_file("test_file.txt")

    assert result == "Hello World"


def test_read_empty_file(file_manager):
    file_manager.create_file("test_file.txt", "")

    result = file_manager.read_file("test_file.txt")

    assert result == ""


def test_read_missing_file(file_manager):
    with pytest.raises(FileNotFoundError):
        file_manager.read_file("test_file.txt")



def test_append_to_existing_file(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    file_manager.append_to_file("test_file.txt", " World")

    assert file_manager.read_file("test_file.txt") == "Hello World"


def test_append_empty_string(file_manager):
    file_manager.create_file("test_file.txt", "Python")

    file_manager.append_to_file("test_file.txt", "")

    assert file_manager.read_file("test_file.txt") == "Python"


def test_append_to_new_file(file_manager):
    file_manager.append_to_file("test_file.txt", "Hello")

    assert file_manager.read_file("test_file.txt") == "Hello"


def test_count_one_line(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    assert file_manager.count_lines("test_file.txt") == 1


def test_count_multiple_lines(file_manager):
    file_manager.create_file("test_file.txt", "A\nB\nC")

    assert file_manager.count_lines("test_file.txt") == 3


def test_count_empty_file(file_manager):
    file_manager.create_file("test_file.txt", "")

    assert file_manager.count_lines("test_file.txt") == 0


def test_count_missing_file(file_manager):
    with pytest.raises(FileNotFoundError):
        file_manager.count_lines("test_file.txt")


def test_is_file_empty(file_manager):
    file_manager.create_file("test_file.txt", "")

    assert file_manager.is_file_empty("test_file.txt") is True


def test_is_file_not_empty(file_manager):
    file_manager.create_file("test_file.txt", "Python")

    assert file_manager.is_file_empty("test_file.txt") is False


def test_is_file_empty_missing_file(file_manager):
    with pytest.raises(FileNotFoundError):
        file_manager.is_file_empty("test_file.txt")