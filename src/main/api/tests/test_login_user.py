# авторизация админа и пользователя
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest



@pytest.mark.api
class TestLoginUser:
    def test_login_admin(self, api_manager: ApiManager) -> None:
        login_user_request = LoginUserRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user( login_user_request)

        assert login_user_request.username == response.user.username, f"Ожидали имя {login_user_request.username}, получено - {response.user.username}"
        assert response.user.role == "ROLE_ADMIN", f"Ожидали роль администратора - ADMIN, получено - {response.user.role}"


    def test_login_user(self, api_manager: ApiManager, create_user_request: CreateUserRequest) -> None:
        response = api_manager.admin_steps.login_user(create_user_request)

        assert create_user_request.username == response.user.username, f"Ожидали имя {create_user_request.username}, получено - {response.user.username}"
        assert response.user.role == "ROLE_USER", f"Ожидали роль пользователя - USER, получено - {response.user.role}"

