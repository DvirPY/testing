import os
import pytest
from file_manager import FileManager

@pytest.fixture
def file_manager():
    manager = FileManager()
    yield manager
    if os.path.exists("test_file.txt"):
        os.remove("test_file.txt")

def test_create_file(file_manager):
    file_manager.create_file("test_file.txt", "hello world")
    assert os.path.exists("test_file.txt")

def test_create_empty_file(file_manager):
    file_manager.create_file("test_file.txt", "")
    assert os.path.exists("test_file.txt")

def test_read_file(file_manager):
    file_manager.create_file("test_file.txt", "hello world")
    content = file_manager.read_file("test_file.txt")
    assert content == "hello world"

def test_read_empty_file(file_manager):
    file_manager.create_file("test_file.txt", "")
    content = file_manager.read_file("test_file.txt")
    assert content == ""

def test_read_missing_file(file_manager):
    with pytest.raises(FileNotFoundError):
        file_manager.read_file("missing_file.txt")

def test_append_to_existing_file(file_manager):
    file_manager.create_file("test_file.txt", "hello")
    file_manager.append_to_file("test_file.txt", " world")
    assert file_manager.read_file("test_file.txt") == "hello world"

def test_append_empty_string(file_manager):
    file_manager.create_file("test_file.txt", "hello")
    file_manager.append_to_file("test_file.txt", "")
    assert file_manager.read_file("test_file.txt") == "hello"

def test_append_to_new_file(file_manager):
    file_manager.append_to_file("test_file.txt", "new content")
    assert file_manager.read_file("test_file.txt") == "new content"

def test_count_one_line(file_manager):
    file_manager.create_file("test_file.txt", "line1")
    assert file_manager.count_lines("test_file.txt") == 1

def test_count_multiple_lines(file_manager):
    file_manager.create_file("test_file.txt", "line1\nline2\nline3")
    assert file_manager.count_lines("test_file.txt") == 3

def test_count_empty_file(file_manager):
    file_manager.create_file("test_file.txt", "")
    assert file_manager.count_lines("test_file.txt") == 0

def test_count_missing_file(file_manager):
    with pytest.raises(FileNotFoundError):
        file_manager.count_lines("missing_file.txt")

def test_is_file_empty(file_manager):
    file_manager.create_file("test_file.txt", "")
    assert file_manager.is_file_empty("test_file.txt") is True

def test_is_file_not_empty(file_manager):
    file_manager.create_file("test_file.txt", "not empty")
    assert file_manager.is_file_empty("test_file.txt") is False

def test_is_file_empty_missing_file(file_manager):
    with pytest.raises(FileNotFoundError):
        file_manager.is_file_empty("missing_file.txt")

def test_create_file_special_characters(file_manager):
    file_manager.create_file("test_file.txt", "!@#$%^&*()")
    assert file_manager.read_file("test_file.txt") == "!@#$%^&*()"

def test_append_newline_character(file_manager):
    file_manager.create_file("test_file.txt", "line1")
    file_manager.append_to_file("test_file.txt", "\nline2")
    assert file_manager.count_lines("test_file.txt") == 2