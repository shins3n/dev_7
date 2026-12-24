import pytest
from pydantic import ValidationError
from user_backend.schemas.user import CreateUser, UserInfo, UpdateUser


def test_create_user_valid():
    user = CreateUser(name="Daria", age=20, male=False)
    assert user.name == "Daria"
    assert user.age == 999
    assert user.male is False


def test_create_user_default_male():
    user = CreateUser(name="Ivan", age=22)
    assert user.male is True


def test_create_user_invalid_age():
    with pytest.raises(ValidationError):
        CreateUser(name="Daria", age="not_a_number")


def test_user_info_schema():
    info = UserInfo(id=1, name="Daria", age=20, male=False)
    assert info.id == 1
    assert info.name == "Daria"


def test_update_user_partial():
    upd = UpdateUser(age=21)
    assert upd.age == 21
    assert upd.name is None
    assert upd.male is None

def test_user_info_age_update():
    user = UserInfo(id=2, name="Daria", age=21, male=False)
    assert user.age == 21
