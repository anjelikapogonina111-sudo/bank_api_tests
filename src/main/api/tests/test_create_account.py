# создание банковского счета пользователем
import pytest
from requests import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.db.crud.user_crud import UserCrudDb as User
from  src.main.api.db.models.account_table import Account


@pytest.mark.api
class TestCreateAccount:
    def test_create_account_valid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest) -> None:
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0, f"Ожидали начальный баланс 0, получен {response.balance}"

        account_from_db = AccountCrudDb.get_account_by_id(db_session, response.id)

        assert account_from_db.id == response.id, "Банковский счет не создан, id аккаунта нет в БД"
        assert account_from_db.balance == response.balance, "Поле - баланс для созданного аккаунта отсутствует в БД"


    def test_create_account_invalid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest) -> None:
        api_manager.user_steps.create_account(create_user_request)
        api_manager.user_steps.create_account(create_user_request)
        api_manager.user_steps.create_account_invalid(create_user_request)

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)

        assert user_from_db is not None, "Пользователь не найден в БД, ошибка!"

        accounts_count = db_session.query(Account).filter_by(user_id=user_from_db.id).count()

        assert accounts_count == 2, f"Ожидали 2 счета, но в БД найден третий счет: {accounts_count}"
