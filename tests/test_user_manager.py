import pytest
from user_manager import UserManager

@pytest.fixture
def user_manager():
    return UserManager()

def test_add_user(user_manager):
    result = user_manager.add_user("dvir", "secure_password123")
    assert result is True

def test_add_duplicate_user(user_manager):
    user_manager.add_user("dvir", "secure_password123")
    with pytest.raises(Exception):
        user_manager.add_user("dvir", "another_password")