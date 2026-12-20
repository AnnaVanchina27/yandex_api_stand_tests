import requests
import configuration
import data


def post_new_user(body):
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
        json=body,
        headers=data.headers
    )


def get_users_table():
    return requests.get(
        configuration.URL_SERVICE + configuration.USERS_TABLE_PATH
    )


def post_main_kits(body, auth_token):
    # копирование заголовков, чтобы не менять исходный словарь data.headers
    headers = data.headers.copy()
    headers["Authorization"] = f"Bearer {auth_token}"
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_KIT_PATH,
        json=body,
        headers=headers
    )


def get_kit_model():
    return requests.get(
        configuration.URL_SERVICE + configuration.KIT_MODEL_PATH
    )
