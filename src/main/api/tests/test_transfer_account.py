# перевод между счетами
import pytest
from requests import Session
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestTransferAccountBank:
    def test_transfer_account(self, db_session: Session, api_manager, create_user_request, transfer_account_request):
        response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)

        assert response.fromAccountIdBalance == 15000.0

        transfer_from_db = Account.get_transfer_transaction_by_account_id(
            db_session,
            from_account_id=transfer_account_request.fromAccountId,
            to_account_id=transfer_account_request.toAccountId
        )

        assert transfer_from_db is not None, "Транзакция перевода не найдена в БД, ошибка!"
        assert transfer_from_db.from_account_id == response.fromAccountId, "ID не совпал"
        assert transfer_from_db.amount == transfer_account_request.amount, "Сумма перевода в БД не совпала с запросом"



    @pytest.mark.parametrize("amount", [499.99, 10001.99])
    def test_transfer_account_invalid(self, db_session: Session, api_manager, amount, create_user_request, transfer_account_request):
        transfer_request = TransferAccountRequest(
            fromAccountId=transfer_account_request.fromAccountId,
            toAccountId=transfer_account_request.toAccountId,
            amount=amount
        )
        response = api_manager.user_steps.transfer_account_invalid(create_user_request, transfer_request)
        assert response.json().get("error") == "Amount must be between 500 and 10000"

        transfer_from_db = Account.get_transfer_transaction_by_account_id(
            db_session,
            from_account_id=transfer_request.fromAccountId,
            to_account_id=transfer_request.toAccountId
        )

        assert transfer_from_db is None, "Транзакция перевода, при отклонении запроса сервером, найдена в БД, ошибка!"
