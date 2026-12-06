# запрос на погашение кредита
import pytest
from requests import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest


@pytest.mark.api
class TestCreditRepayAccount:
    def test_credit_repay(self,
        db_session: Session,
        api_manager: ApiManager,
        create_credit_user: CreateUserRequest,
        repay_credit: RepayCreditRequest
    ) -> None:
        response = api_manager.user_steps.repay_credit_account(create_credit_user, repay_credit)

        assert response.amountDeposited == repay_credit.amount, f"Ожидали сумму на погашение кредита {repay_credit.amount}, получено - {response.amountDeposited}"

        repay_credit_from_db = Credit.get_repay_credit_by_account(db_session, repay_credit.accountId)

        assert repay_credit_from_db is not None, "Запись о погашении кредита в БД не найдена, ошибка!"
        assert repay_credit_from_db.amount == repay_credit.amount, "Сумма погашения кредита в БД не совпадает с суммой запроса, ошибка!"


    def test_credit_repay_invalid(self,
        db_session: Session,
        api_manager: ApiManager,
        create_credit_user: CreateCreditUserRequest,
        invalid_credit_repay: RepayCreditRequest
    ) -> None:
        response = api_manager.user_steps.repay_credit_invalid(create_credit_user, invalid_credit_repay)

        assert response.json().get("error"), response.text

        repay_credit_from_db = Credit.get_repay_credit_by_account(db_session, invalid_credit_repay.accountId)
        balance_before = repay_credit_from_db.balance
        db_session.refresh(repay_credit_from_db)

        assert repay_credit_from_db is not None, "Запись о погашении кредита в БД не найдена, ошибка!"
        assert repay_credit_from_db.balance == balance_before, "Остаток долга изменился после отклоненного запроса на погашение кредита, ошибка!"
