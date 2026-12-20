import os

# URL_SERVICE хранит базовый URL веб-сервиса, который используется для доступа к API или другим ресурсам.
# Значение можно переопределить переменной окружения BASE_URL.
# Пример значения: "https://api.example.com"
URL_SERVICE = os.getenv(
    "BASE_URL",
    "https://09a09c72-2449-4331-a218-b743201b6191.serverhub.praktikum-services.ru",
)

# DOC_PATH содержит путь к документации веб-сервиса.
# Этот путь используется для формирования полного URL пути к документации, добавляя его к базовому URL сервиса.
# В результате получится что-то вроде "https://api.example.com/docs/"
DOC_PATH = "/docs/"
LOG_MAIN_PATH = "/api/logs/main/"
USERS_TABLE_PATH = "/api/db/resources/user_model.csv"
CREATE_USER_PATH = "/api/v1/users/"
PRODUCTS_KITS_PATH = "/api/v1/products/kits/"
KIT_MODEL_PATH = "/api/db/resources/kit_model.csv"
CREATE_KIT_PATH = "/api/v1/kits"
