# Импортируем модуль sender_stand_request, содержащий функции для отправки HTTP-запросов к API.
import sender_stand_request

# Импортируем модуль data, в котором определены данные, необходимые для HTTP-запросов.
import data

# Допустимое количество символов (511)
NAME_511_LETTERS = (
    "Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabC"
)

# Количество символов больше допустимого (512)
NAME_512_LETTERS = (
    "Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
    "abcdabcdabcdabcdabcdabcdabcdabcD"
)


# эта функция меняет значения в параметре name
def get_kit_body(name):
    # копирование словаря с телом запроса из файла data.py, чтобы не потерять данные в исходном словаре
    current_body = data.kit_body.copy()
    # изменение значения в поле name
    current_body["name"] = name
    # возвращается новый словарь с нужным значением name
    return current_body


# Функция для позитивной проверки
def positive_assert(name, auth_token):
    # В переменную kit_body сохраняется обновлённое тело запроса
    kit_body = get_kit_body(name)
    # В переменную kit_response сохраняется результат запроса на создание набора
    kit_response = sender_stand_request.post_main_kits(kit_body, auth_token)

    # Проверяется, что код ответа равен 201
    assert kit_response.status_code == 201
    # Проверяется, что в ответе поле name совпадает с полем name в запросе
    assert kit_response.json()["name"] == kit_body["name"]


# Функция для негативной проверки
def negative_assert_symbol(name, auth_token):
    # В переменную kit_body сохраняется обновлённое тело запроса
    kit_body = get_kit_body(name)
    # В переменную kit_response сохраняется результат запроса на создание набора
    kit_response = sender_stand_request.post_main_kits(kit_body, auth_token)

    # Проверка, что код ответа равен 400
    assert kit_response.status_code == 400
    # Проверка, что в теле ответа атрибут "code" равен 400
    assert kit_response.json()["code"] == 400
    # Проверка, что в теле ответа атрибут "message" не пустой
    assert kit_response.json()["message"] != ""


# Тест 1. Успешное создание набора
# Параметр name состоит из 1 символа
def test_create_kit_1_letter_in_name_get_success_response(auth_token):
    positive_assert("a", auth_token)


# Тест 2. Успешное создание набора
# Параметр name состоит из 511 символов
def test_create_kit_511_letter_in_name_get_success_response(auth_token):
    positive_assert(NAME_511_LETTERS, auth_token)


# Тест 3. Ошибка
# Параметр name состоит из пустой строки
def test_create_kit_empty_name_get_error_response(auth_token):
    negative_assert_symbol("", auth_token)


# Тест 4. Ошибка
# Параметр name состоит из 512 символов
def test_create_kit_512_letter_in_name_get_error_response(auth_token):
    negative_assert_symbol(NAME_512_LETTERS, auth_token)


# Тест 5. Успешное создание набора
# Параметр name состоит из английских букв
def test_create_kit_english_letter_in_name_get_success_response(auth_token):
    positive_assert("QWErty", auth_token)


# Тест 6. Успешное создание набора
# Параметр name состоит из русских букв
def test_create_kit_russian_letter_in_name_get_success_response(auth_token):
    positive_assert("Мария", auth_token)


# Тест 7. Успешное создание набора
# Параметр name состоит из спецсимволов
def test_create_kit_special_symbol_in_name_get_success_response(auth_token):
    positive_assert("№%@", auth_token)


# Тест 8. Успешное создание набора
# Параметр name содержит пробелы
def test_create_kit_has_space_in_name_get_success_response(auth_token):
    positive_assert("Человек и КО", auth_token)


# Тест 9. Успешное создание набора
# Параметр name состоит из цифр
def test_create_kit_number_in_name_get_success_response(auth_token):
    positive_assert("123", auth_token)


# Тест 10. Ошибка
# В запросе нет параметра name
def test_create_kit_no_name_get_error_response(auth_token):
    # Копируется словарь с телом запроса из файла data.py в переменную kit_body
    kit_body = data.kit_body.copy()
    # Удаление параметра name из запроса
    kit_body.pop("name")
    # Отправка запроса на создание набора
    kit_response = sender_stand_request.post_main_kits(kit_body, auth_token)

    # Проверка, что код ответа равен 400
    assert kit_response.status_code == 400
    # Проверка, что в теле ответа атрибут "code" равен 400
    assert kit_response.json()["code"] == 400
    # Проверка, что в теле ответа атрибут "message" не пустой
    assert kit_response.json()["message"] != ""


# Тест 11. Ошибка
# Тип параметра name: число
def test_create_kit_has_number_type_name_get_error_response(auth_token):
    negative_assert_symbol(123, auth_token)
