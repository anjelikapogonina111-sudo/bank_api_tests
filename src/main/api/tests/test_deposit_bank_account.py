# пополнение банковского счета
import pytest
from requests import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestDepositBankAccount:
    def test_deposit_account_valid(self,
        db_session: Session,
        api_manager: ApiManager,
        create_user_request: CreateUserRequest,
        deposit_account_request: DepositAccountRequest,
        create_account_response: CreateAccountResponse
    ) -> None:
        response = api_manager.user_steps.deposit_account(
            create_user_request,
            deposit_account_request
        )

        expected_balance = create_account_response.balance + deposit_account_request.amount

        assert response.balance == expected_balance, f"Ожидали баланс {expected_balance}, получен баланс - {response.balance}"

        transaction_from_db = Account.get_deposit_transaction_by_account_id(db_session, deposit_account_request.accountId)

        assert transaction_from_db is not None, "Счет не найден в БД"
        assert transaction_from_db.to_account_id == response.id, "ID не совпадают"


    @pytest.mark.parametrize("amount", [999.99, 9001.99])
    def test_deposit_account_invalid(self,
        db_session: Session,
        api_manager, amount,
        create_user_request: CreateUserRequest,
        create_account_response: CreateAccountResponse

    ) -> None:
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)
        response = api_manager.user_steps.deposit_account_invalid(create_user_request, deposit_account_request)

        assert response.json().get("error"), response.text

        transaction_from_db = Account.get_deposit_transaction_by_account_id(db_session, deposit_account_request.accountId)
        assert transaction_from_db is None, "Найдена транзакция в БД после отклоненного запроса на пополнение счета"
