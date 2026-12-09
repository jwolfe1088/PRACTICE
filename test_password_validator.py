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


@pytest.mark.parametrize("password", [
    "abc def", #length too short, uses space and no number
    "abcde fghijklmnopqr21", #length too long, uses space
    " abcde7", #too short and uses a space
    "abcdefg", #length too short and no number
    "abcdefghijklmnopqrstu", #length too long and no number
    "abcd efghij" #no number and uses space
])
def test_invalid_combined_rules(password):
    assert validate_password(password) is False