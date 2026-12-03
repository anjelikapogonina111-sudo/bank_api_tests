from src.main.api.fixtures.credit_user_fixture import create_credit_user
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps
from src.main.api.foundation.requesters.crud_requester import CrudRequester



class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            endpoint= Endpoint.CREATE_ACCOUNT,
            response_specs= ResponseSpecs.request_created()
        ).post()
        return response

    def create_account_invalid(self, create_user_request: CreateUserRequest):
        response = CrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            endpoint= Endpoint.CREATE_ACCOUNT,
            response_specs= ResponseSpecs.request_confliсt()
        ).post()
        return response

    def deposit_account(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = ValidateCrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            endpoint= Endpoint.DEPOSIT_ACCOUNT,
            response_specs= ResponseSpecs.request_ok()
        ).post(deposit_account_request)
        return response

    def deposit_account_invalid(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = CrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            endpoint= Endpoint.DEPOSIT_ACCOUNT,
            response_specs= ResponseSpecs.request_bad()
        ).post(deposit_account_request)
        return response

    def transfer_account(self, create_user_request: CreateUserRequest, transfer_account_request: TransferAccountRequest):
        response = ValidateCrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            endpoint= Endpoint.TRANSFER_ACCOUNT,
            response_specs= ResponseSpecs.request_ok()
        ).post(transfer_account_request)
        return response

    def transfer_account_invalid(self, create_user_request: CreateUserRequest, transfer_account_request: TransferAccountRequest):
        response = CrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            endpoint= Endpoint.TRANSFER_ACCOUNT,
            response_specs= ResponseSpecs.request_bad()
        ).post(transfer_account_request)
        return response

    def credit_account_request(self, create_credit_user, credit_request: CreditRequest):
        response = ValidateCrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_credit_user.username, password=create_credit_user.password),
            endpoint= Endpoint.CREDIT_ACCOUNT,
            response_specs= ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def credit_account_invalid(self, create_credit_user, credit_request: CreditRequest):
        response = CrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_credit_user.username, password=create_credit_user.password),
            endpoint= Endpoint.CREDIT_ACCOUNT,
            response_specs= ResponseSpecs.request_bad()
        ).post(credit_request)
        return response

    def repay_credit_account(self, create_credit_user, repay_credit_request: RepayCreditRequest):
        response = ValidateCrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_credit_user.username, password=create_credit_user.password),
            endpoint= Endpoint.REPAY_CREDIT_ACCOUNT,
            response_specs= ResponseSpecs.request_ok()
        ).post(repay_credit_request)
        return response

    def repay_credit_invalid(self, create_credit_user, repay_credit_request: RepayCreditRequest):
        response = CrudRequester(
            request_specs= RequestSpecs.auth_headers(username=create_credit_user.username, password=create_credit_user.password),
            endpoint= Endpoint.REPAY_CREDIT_ACCOUNT,
            response_specs= ResponseSpecs.request_unprocess()
        ).post(repay_credit_request)
        return response
