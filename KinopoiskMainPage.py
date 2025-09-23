from selenium.webdriver.common.by import By
import allure

css_selector_search = "button.styles_root__wLB_G.styles_submit__KkHEO"
css_selector_filter = "input.el_18.submit.nice_button"
url = "https://www.kinopoisk.ru/"


class Main_page:

    @allure.step("Открытие главной страницы.")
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

    @allure.step("Ввод значений в поле ПОИСК.")
    def search_button(self, data):
        """
        Вводит значение в поле Поиск и осуществляет поиск.
        :param data: str — текст, который вводится в поле. Название фильма.
        :return: str - текст, указывающий кратко результаты поиска.
        """
        self._driver.find_element(By.CSS_SELECTOR, "input").send_keys(data)
        self._driver.implicitly_wait(4)
        self._driver.find_element(By.CSS_SELECTOR, css_selector_search).click()
        self._driver.execute_script("document.body.style.zoom='25%'")
        info = self._driver.find_element(By.CSS_SELECTOR, "span.search_results_topText").text
        return info
