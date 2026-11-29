import allure
from clients.users.users_schema import CreateUserRequestSchema, CreateUserResponseSchema, GetUserResponseSchema
from clients.users.users_schema import UserSchema
from tools.assertions.base import assert_equal
from tools.logger import get_logger

logger = get_logger("USERS_ASSERTIONS")


@allure.step("Check create user response")
def assert_create_user_response(request: CreateUserRequestSchema, response: CreateUserResponseSchema):
    """
    Проверяет что ответ на создание пользователя соответствует запросу.

    :param request: Исходный зарос на создание пользователя.
    :param response: Ответ API с данными пользователя.
    :raises AssertionError: Если хотя бы одно поле не совпадает.
    """
    logger.info("Check create user response")

    assert_equal(response.user.email, request.email, "email")
    assert_equal(response.user.last_name, request.last_name, "last_name")
    assert_equal(response.user.first_name, request.first_name, "first_name")
    assert_equal(response.user.middle_name, request.middle_name, "middle_name")


@allure.step("Check user")
def assert_user(actual: UserSchema, expected: UserSchema):
    """
    Проверяет что ответ, на запрос получения данных пользователя соответствует ответу, на запрос создания пользователя.

    :param actual: Данные пользователя полученные в запросе на получение данных о пользователе.
    :param expected: Данные пользователя полученные при создании пользователя.
    :raises AssertionError: Если полученные данные о пользователе не совпадают с данными полученными при его создании.
    """
    logger.info("Check user")

    assert_equal(actual.id, expected.id, "user_id")
    assert_equal(actual.email, expected.email, "email")
    assert_equal(actual.last_name, expected.last_name, "last_name")
    assert_equal(actual.first_name, expected.first_name, "first_name")
    assert_equal(actual.middle_name, expected.middle_name, "middle_name")


@allure.step("Check get user response")
def assert_get_user_response(get_user_response: GetUserResponseSchema, create_user_response: CreateUserResponseSchema):
    """
    Проверяет, что данные пользователя совпадают с данными полученными при его создании:

    :param get_user_response: Данные в ответе на запрос получения данных пользователя.
    :param create_user_response: Данные в ответе на запрос создания пользователя.
    :return:
    """
    logger.info("Check get user response")

    assert_user(get_user_response.user, create_user_response.user)
