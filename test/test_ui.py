from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from KinopoiskMainPage import Main_page
from KinopoiskFilter import Main_page_filter
import allure
import pytest

css_selector_search = "button.styles_root__wLB_G.styles_submit__KkHEO"
css_selector_filter = "a.styles_advancedSearch__gn_09"
url = "https://www.kinopoisk.ru/"


@allure.title("Тестирование UI Кинопоиска.")
@allure.description("Набор тестов для автоматизация проверок по Функциональному чек-листу.")
@allure.feature("Функциональное тестирование. Позитивные проверки.")
@pytest.mark.parametrize(
    "input_name_movie, expected",
    [
        ('Свадьба', "поиск: Свадьба"),
        ('wedding', "поиск: wedding"),
        ("Ирония судьбы", "поиск: Ирония судьбы"),
    ]
)
def test_search_field(input_name_movie, expected):
    with allure.step("Открытие главной страницы в браузере."):
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        search_field = Main_page(driver)
    with allure.step("Ввод названия фильма в поисковую строку."):
        result = search_field.search_button(input_name_movie)
    with allure.step("Проверка на соответствие"):
        assert result.split("•")[0] == expected
    with allure.step("Закрытие браузера."):
        driver.quit()


@allure.title("Тестирование UI Кинопоиска.Поиск с фильтром по году.")
@allure.feature("Функциональное тестирование. Позитивная проверка.")
def test_search_by_filter_year():
    with allure.step("Открытие главной страницы в браузере."):
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        search_field = Main_page_filter(driver)
    with allure.step("Ввод года в поисковую строку."):
        result = search_field.search_by_year('2003')
    with allure.step("Проверка на соответствие"):
        assert result != 0
    with allure.step("Закрытие браузера."):
        driver.quit()


@allure.title("Тестирование UI Кинопоиска.Поиск с фильтром по стране.")
@allure.feature("Функциональное тестирование. Позитивная проверка.")
def test_search_by_filter_country():
    with allure.step("Открытие главной страницы в браузере."):
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        search_field = Main_page_filter(driver)
    with allure.step("Ввод страны в поисковую строку."):
        result = search_field.search_by_country("Россия")
    with allure.step("Проверка на соответствие"):
        assert result == '«Россия»'
    with allure.step("Закрытие браузера."):
        driver.quit()


@allure.title("Тестирование UI Кинопоиска.Поиск с фильтром по жанру.")
@allure.feature("Функциональное тестирование. Позитивная проверка.")
def test_search_by_filter_genre():
    with allure.step("Открытие главной страницы в браузере."):
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        search_field = Main_page_filter(driver)
    with allure.step("Ввод жанры в поисковую строку."):
        result = search_field.search_by_genre("боевик")
    with allure.step("Проверка на соответствие"):
        assert result != 0
    with allure.step("Закрытие браузера."):
        driver.quit()


@allure.title("Тестирование UI Кинопоиска.Поиск с фильтром по Имени актера/...")
@allure.feature("Функциональное тестирование. Позитивная проверка.")
@pytest.mark.parametrize(
    "input_name, expected",
    [
        ('Андрей', "поиск: Андрей "),
    ]
)
def test_search_by_filter_name(input_name, expected):
    with allure.step("Открытие главной страницы в браузере."):
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        search_field = Main_page_filter(driver)
    with allure.step("Ввод имени в поисковую строку."):
        result = search_field.search_by_name_man(input_name)
    with allure.step("Проверка на соответствие"):
        assert result[0] != 0
        assert result[1].split("•")[0] == expected
    with allure.step("Закрытие браузера."):
        driver.quit()
