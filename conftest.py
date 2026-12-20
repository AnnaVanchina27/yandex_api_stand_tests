import pytest

import data
import sender_stand_request


def create_user_and_get_token():
    # копирование словаря с телом запроса из файла data.py, чтобы не потерять данные в исходном словаре
    user_body = data.user_body.copy()
    # создание пользователя и получение токена авторизации
    response = sender_stand_request.post_new_user(user_body)
    return response.json()["authToken"]


@pytest.fixture(scope="module")
def auth_token():
    # токен создаётся при запуске тестов модуля, а не во время сбора тестов
    return create_user_and_get_token()
