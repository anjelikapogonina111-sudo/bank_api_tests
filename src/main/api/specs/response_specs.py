# создаем методы для проверки статусов кодов
# статус коды, которые повторяются 200(статус ОК), 201(статус CREATED), 400

from requests import Response
from http import HTTPStatus



class ResponseSpecs:
    @staticmethod
    def request_ok():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.OK, response.text
        return confirm


    @staticmethod
    def request_created():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CREATED, response.text

        return confirm

    @staticmethod
    def request_bad():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.BAD_REQUEST, response.text

        return confirm

    @staticmethod
    def request_confliсt():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CONFLICT, response.text

        return confirm

    @staticmethod
    def request_unprocess():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, response.text
        return confirm
