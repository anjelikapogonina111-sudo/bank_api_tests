# негативный тест -> возвращает "сырой" ответ от сервера в виде response
from typing import Optional
from requests import Response
import requests
from src.main.api.configs.config import Config
from src.main.api.models.base_model import BaseModel
from src.main.api.foundation.http_requester import HTTPRequester
import allure


class CrudRequester(HTTPRequester):
    def post(self, model: Optional[BaseModel] = None) -> Response:
        body_request = model.model_dump() if model is not None else ""

        with allure.step(f"POST {Config.fetch("backendUrl")}{self.endpoint.value.url}"):
            allure.attach(str(body_request), "Request body", allure.attachment_type.JSON)

        response = requests.post(
            url= f"{Config.fetch("backendUrl")}{self.endpoint.value.url}",
            json=body_request,
            headers= self.request_specs

        )

        allure.attach(
            response.text,
            "Request body",
            allure.attachment_type.JSON
        )

        self.response_specs(response)
        return response


    def delete(self, user_id: int) -> Response:
        response = requests.delete(
            url= f"{Config.fetch("backendUrl")}{self.endpoint.value.url}",
            headers= self.request_specs
        )
        self.response_specs(response)
        return response
