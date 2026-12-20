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


# эта функция меняет значения в параметре name
def get_kit_body(name):
    # копирование словаря с телом запроса из файла data.py, чтобы не потерять данные в исходном словаре
    current_body = data.kit_body.copy()
    # изменение значения в поле name
    current_body["name"] = name
    # возвращается новый словарь с нужным значением name
    return current_body


# Функция проверяет, что созданный набор сохранился в таблице kit_model
def assert_kit_in_kit_model(name, auth_token):
    # В переменную kit_body сохраняется обновлённое тело запроса
    kit_body = get_kit_body(name)
    # В переменную kit_response сохраняется результат запроса на создание набора
    kit_response = sender_stand_request.post_main_kits(kit_body, auth_token)
    # В переменную kits_table_response сохраняется результат запроса на получение данных из таблицы kit_model
    kits_table_response = sender_stand_request.get_kit_model()

    # Из ответа на создание набора извлекается идентификатор
    kit_id = kit_response.json()["id"]
    # Проверка, что набор есть в таблице kit_model и он единственный
    assert kits_table_response.text.count(f"{kit_id},{kit_body['name']}") == 1


# Тест 1. Набор с именем из 1 символа сохраняется в kit_model
def test_create_kit_1_letter_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model("a", auth_token)


# Тест 2. Набор с именем из 511 символов сохраняется в kit_model
def test_create_kit_511_letter_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model(NAME_511_LETTERS, auth_token)


# Тест 3. Набор с именем из английских букв сохраняется в kit_model
def test_create_kit_english_letter_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model("QWErty", auth_token)


# Тест 4. Набор с именем из русских букв сохраняется в kit_model
def test_create_kit_russian_letter_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model("Мария", auth_token)


# Тест 5. Набор с именем из спецсимволов сохраняется в kit_model
def test_create_kit_special_symbol_letter_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model("№%@", auth_token)


# Тест 6. Набор с пробелами в имени сохраняется в kit_model
def test_create_kit_has_space_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model("Человек и КО", auth_token)


# Тест 7. Набор с именем из цифр сохраняется в kit_model
def test_create_kit_number_in_name_in_kit_model(auth_token):
    assert_kit_in_kit_model("123", auth_token)
