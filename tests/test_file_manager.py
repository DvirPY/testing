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
   pass



def test_create_empty_file(file_manager):
    pass


def test_read_file(file_manager):
    pass

def test_read_empty_file(file_manager):
    pass



def test_read_missing_file(file_manager):
    pass



def test_append_to_existing_file(file_manager):
    pass




def test_append_empty_string(file_manager):
    pass



def test_append_to_new_file(file_manager):
    pass



def test_count_one_line(file_manager):
    pass




def test_count_multiple_lines(file_manager):
    pass



def test_count_empty_file(file_manager):
    pass



def test_count_missing_file(file_manager):
    pass



def test_is_file_empty(file_manager):
    pass


def test_is_file_not_empty(file_manager):
    pass


def test_is_file_empty_missing_file(file_manager):
    pass