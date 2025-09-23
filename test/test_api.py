from KinopoiskAPI import API
import allure
import pytest

token = "ВВЕДИТЕ ПОЛУЧЕННЫЙ КЛЮЧ"
base_url = "https://api.kinopoisk.dev/v1.4/"


@allure.title("Поиск фильма по названию.")
@allure.description("Тест проверяет осуществление поиска фильма, в названии которого есть слово или словосочетание указанное в поле ввода.")
@allure.feature("Поисковая строка. Позитивная проверка.")
@allure.severity("CRITICAL")
def test_search_by_name():
    api_element = API(base_url)
    search = api_element.search_by_name(token, "Матрица")
    assert search == 200


@allure.title("Поиск фильма с помощью фильтра по имени актера.")
@allure.description("Тест проверяет осуществление поиска фильма с указанием фильтра по Имени актера.")
@allure.feature("Поиск с фильтром. Позитивная проверка.")
@allure.severity("CRITICAL")
def test_filter_by_name():
    api_element = API(base_url)
    search = api_element.search_by_name_actor(token, "Андрей")
    assert search == 200


@allure.title("Поиск фильма с помощью фильтра по жанру кино.")
@allure.description("Тест проверяет осуществление поиска фильма с указанием фильтра по жанру.")
@allure.feature("Поиск с фильтром. Позитивная проверка.")
@allure.severity("CRITICAL")
def test_filter_by_genre():
    api_element = API(base_url)
    search = api_element.search_by_genre(token, "movie")
    assert search == 200


@allure.title("Поиск фильма по названию. Пустое поле.")
@allure.description("Тест проверяет осуществление поиска c введенным пустым полем в Поисковое поле.")
@allure.feature("Поисковая строка. Негативная проверка.")
@allure.severity("CRITICAL")
@pytest.mark.xfail
def test_search_by_name_none_field():
    api_element = API(base_url)
    search = api_element.search_by_name(token, "")
    assert search == 404


@allure.title("Поиск фильма по названию.Специальные символы")
@allure.description("Тест проверяет осуществление поиска фильма с введенными специальными символами в Поисковое поле.")
@allure.feature("Поисковая строка. Негативная проверка.")
@allure.severity("CRITICAL")
@pytest.mark.xfail
def test_search_by_name_spec_symbol():
    api_element = API(base_url)
    search = api_element.search_by_name(token, "!№;%:?")
    assert search == 404
