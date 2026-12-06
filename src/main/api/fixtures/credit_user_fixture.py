import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest



@pytest.fixture
def create_credit_user(api_manager: ApiManager) -> CreateCreditUserRequest:
    credit_user = RandomModelGenerator.generate(CreateCreditUserRequest)
    api_manager.admin_steps.create_user(credit_user)

    return credit_user
