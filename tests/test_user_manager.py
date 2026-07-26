import pytest
from user_manager import UserManager


@pytest.fixture
def user_manager():
    """Creates a fresh instance of a UserManager before each test"""
    return UserManager()

def test_add_user(user_manager):
    pass


def test_add_duplicate_user(user_manager):
    pass

