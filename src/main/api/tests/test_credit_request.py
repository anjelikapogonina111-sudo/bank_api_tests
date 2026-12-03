# запрос на получение кредита пользователем с ролью user_credit_secret
import pytest
from requests import Session
from src.main.api.models.credit_request import CreditRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestCreditRequest:
    def test_credit_request(self, db_session: Session, api_manager, create_credit_user, create_credit_request):
        response = api_manager.user_steps.credit_account_request(create_credit_user, create_credit_request)

        assert response.balance == 20000.0

        credit_from_db = Credit.get_credit_by_account_id(db_session, create_credit_request.accountId)

        assert credit_from_db is not None, "Запись по кредиту не найдена в БД, ошибка!"
        assert credit_from_db.id == response.creditId, "ID кредита не совпал с ID в ответе от сервера, ошибка!"
        assert credit_from_db.amount == create_credit_request.amount, "Сумма в БД не совпадет с суммой из запроса"



    @pytest.mark.parametrize("amount", [4999.99, 15001.99])
    def test_credit_request_invalid(self, db_session: Session, api_manager, amount, create_credit_user, credit_account_response):
        credit_request = CreditRequest(
            accountId=credit_account_response.id,
            amount=amount,
            termMonths=12
        )
        response = api_manager.user_steps.credit_account_invalid(create_credit_user, credit_request)

        assert response.json().get("error") == "Amount must be between 5000 and 15000"

        credit_from_db = Credit.get_credit_by_account_id(db_session, credit_request.accountId)

        assert credit_from_db is None, "Запись по кредиту найдена в БД, ошибка!"
