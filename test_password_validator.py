import pytest
from password_validator import validate_password

@pytest.mark.parametrize("password", [
    "abcdefg8",
    "abcdefghijklmnopqr20",
    "abcdefghij13"
])
def test_valid_password(password):
    assert validate_password(password) is True

@pytest.mark.parametrize("password", [
    "abcdef7",
    "abcdefghijklmnopqrs21",
])
def test_invalid_length(password):
    assert validate_password(password) is False

@pytest.mark.parametrize("password", [
    " abcdef8",
    "abcdef8 ",
    "a                 20"
])
def test_invalid_space(password):
    assert validate_password(password) is False

@pytest.mark.parametrize("password", [
    "abcdefgh",
    "abcdefghijklmnopqrst",
    "abcdefghijklmn"
])
def test_invalid_no_number(password):
    assert validate_password(password) is False