# авторизация админа и создание нового пользователя
import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.user_crud import UserCrudDb as User


@pytest.mark.api
class TestCreateUser:
    @pytest.mark.parametrize(
        "create_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )

    def test_create_user_valid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest) -> None:
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username, f"Ожидали имя пользователя {create_user_request.username}, получено - {response.username}"
        assert create_user_request.role == response.role, f"Ожидали роль {create_user_request.role}, получено - {response.role}"

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db.username == create_user_request.username, "Созданного пользователя нет в БД, ошибка!"


    @pytest.mark.parametrize(
        "username, password",
        [
            ("ab", "Pas!sw0rd"),
            ("авс", "Pas!sw0rd"),
            ("max2000000000012345", "Pas!sw0rd"),
            ("abc!%", "Pas!sw0r"),
            ("Max2002", "Pas!sw"),
            ("Max2001", "abcngddkj"),
            ("Max2001", "Passw0r"),
            ("Max2001", "Pas!swr")
        ]
    )

    def test_create_user_invalid(self, api_manager: ApiManager, db_session: Session, username: str, password: str) -> None:
        create_user_request = CreateUserRequest(username=username, password=password, role="USER_ROLE")
        api_manager.admin_steps.create_user_invalid(create_user_request)

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db is None, "Пользователь создан, ошибка!"
