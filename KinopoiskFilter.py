from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

css_selector_filter = "input.el_18.submit.nice_button"
css_selector_filter_by_name = "input.el_8.submit.nice_button"
url = "https://www.kinopoisk.ru/s/"


class Main_page_filter:

    @allure.step("Открытие страницы поиска с фильтрами.")
    def __init__(self, driver):
        """
        Конструктор класса Main_page.
        Открывает главную страницу Кинопоиска и подтверждает, что не робот.
        При отсутствии SmartCaptcha закомментировать помеченную строчку.
        :param driver: WebDriver — объект драйвера Selenium.
        """
        self._driver = driver
        self._driver.get(url)
        self._driver.maximize_window()
        # Строчка ниже, которую при необходимости закомментировать.
        self._driver.find_element(By.ID, "js-button").click()
        self._driver.execute_script("document.body.style.zoom='25%'")

    @allure.step("Поиск по году.")
    def search_by_year(self, year):
        """
        Вводит год с последующим поиском.
        :param year: str — текст, который вводится в поле.
        :return: int - количественный результат поиска на одной странице.
        """
        WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located((By.ID, "year")))
        self._driver.execute_script("document.body.style.zoom='25%'")
        self._driver.find_element(By.ID, "year").send_keys(year)
        WebDriverWait(self._driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, css_selector_filter)))
        self._driver.find_element(By.CSS_SELECTOR, css_selector_filter).click()
        WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.search_results_topText")))
        self._driver.execute_script("document.body.style.zoom='25%'")
        count_element = self._driver.find_elements(By.CSS_SELECTOR, "div.element")
        return len(count_element)

    @allure.step("Поиск по стране.")
    def search_by_country(self, country):
        """
        Вводит название страны с последующим поиском.
        :param country: str — текст, который вводится в поле.
        :return: str — текст, который выводится в заголовке страницы.
        """
        WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located((By.ID, "country")))
        self._driver.execute_script("document.body.style.zoom='25%'")
        self._driver.find_element(By.ID, "country").send_keys(country)
        WebDriverWait(self._driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, css_selector_filter)))
        self._driver.find_element(By.CSS_SELECTOR, css_selector_filter).click()
        country_name = self._driver.find_element(By.CSS_SELECTOR, "span.text-blue").text
        return country_name

    @allure.step("Поиск по жанру.")
    def search_by_genre(self, genre):
        """
        Вводит жанр с последующим поиском.
        :param genre: str — текст, который вводится в поле.
        :return: int - количественный результат поиска на одной странице.
        """
        WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located((By.ID, "m_act[genre]")))
        self._driver.execute_script("document.body.style.zoom='25%'")
        self._driver.find_element(By.ID, "m_act[genre]").send_keys(genre)
        self._driver.find_element(By.ID, "m_act[genre_and]").click()
        WebDriverWait(self._driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, css_selector_filter)))
        self._driver.find_element(By.CSS_SELECTOR, css_selector_filter).click()
        count_element = self._driver.find_elements(By.CSS_SELECTOR, "div.element")
        return len(count_element)

    @allure.step("Поиск по имени актера/...")
    def search_by_name_man(self, name):
        """
        Вводит имя актера/режиссера/сценариста... с последующим поиском.
        :param name: str — текст, который вводится в поле.
        :return: int - количественный результат поиска на одной странице.
                 str - текст, указывающий кратко результаты поиска.
        """
        self._driver.execute_script("document.body.style.zoom='25%'")
        WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located((By.ID, "find_people")))
        self._driver.find_element(By.ID, "find_people").send_keys(name)
        WebDriverWait(self._driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, css_selector_filter_by_name)))
        self._driver.find_element(By.CSS_SELECTOR, css_selector_filter_by_name).click()
        WebDriverWait(self._driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.search_results_topText")))
        count_element = self._driver.find_elements(By.CSS_SELECTOR, "div.element")
        info = self._driver.find_element(By.CSS_SELECTOR, "span.search_results_topText").text
        return len(count_element), info
