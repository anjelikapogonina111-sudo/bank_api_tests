# пополнение банковского счета
import pytest
from requests import Session
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestDepositBankAccount:
    def test_deposit_account_valid(self, db_session: Session, api_manager, create_user_request, deposit_account_request):
        response = api_manager.user_steps.deposit_account(
            create_user_request,
            deposit_account_request
        )

        assert response.balance == 9000.0

        transaction_from_db = Account.get_deposit_transaction_by_account_id(db_session, deposit_account_request.accountId)

        assert transaction_from_db is not None, "Счет не найден в БД"
        assert transaction_from_db.to_account_id == response.id, "ID не совпадают!"


    @pytest.mark.parametrize("amount", [999.99, 9001.99])
    def test_deposit_account_invalid(self, db_session: Session, api_manager, amount, create_user_request, create_account_response):
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)
        response = api_manager.user_steps.deposit_account_invalid(create_user_request, deposit_account_request)

        assert response.json().get("error"), response.text

        transaction_from_db = Account.get_deposit_transaction_by_account_id(db_session, deposit_account_request.accountId)
        assert transaction_from_db is None, "Найдена транзакция в БД после отклоненного запроса на пополнение счета"
