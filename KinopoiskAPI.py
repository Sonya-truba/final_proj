import requests
import allure


class API:

    def __init__(self, base_url) -> None:
        self.url = base_url

    @allure.step("Поиск по названию,с ограничением по количеству полученных запросов")
    def search_by_name(self, token, title):
        """
        Осуществляет поиск по названию фильма.
        Отправляет GET-запрос.
        Имеет заданное ограничение по количеству результатов - 10 (параметр limit).
        :param token: str — API-ключ, который заполняется перед выполнением тестов.
        :param title: str — текст, который вводится в поле. Название фильма.
        :return: str - статус код выполненного запроса
        """
        headers = {
            'X-API-KEY': token,
            'accept': 'application/json'
        }
        parameters = {
            'page': 1,
            'limit': 10,
            'query': title
        }
        resp = requests.get(self.url + 'movie/search', headers=headers, params=parameters)
        return resp.status_code

    @allure.step("Поиск по жанру.")
    def search_by_genre(self, token, genre):
        """
        Осуществляет поиск по жанру фильма.
        Отправляет GET-запрос.
        Имеет заданное ограничение по количеству результатов - 3 (параметр limit).
        :param token: str — API-ключ, который заполняется перед выполнением тестов.
        :param genre: str — текст, который вводится в поле. Название жанра фильма.
        :return: str - статус код выполненного запроса.
        """
        headers = {
            'X-API-KEY': token,
            'accept': 'application/json'
        }
        parameters = {
            'page': 1,
            'limit': 3,
            'type': genre
        }
        resp = requests.get(self.url + 'movie', headers=headers, params=parameters)
        return resp.status_code

    @allure.step("Поиск по актеру.")
    def search_by_name_actor(self, token, actor):
        """
        Осуществляет поиск по имени актера.
        Отправляет GET-запрос.
        Имеет заданное ограничение по количеству результатов - 5 (параметр limit).
        :param token: str — API-ключ, который заполняется перед выполнением тестов.
        :param actor: str — текст, который вводится в поле. Имя и/или фамилия актера.
        :return: str - статус код выполненного запроса.
        """
        headers = {
            'X-API-KEY': token,
            'accept': 'application/json'
        }
        parameters = {
            'page': 1,
            'limit': 5,
            'query': actor
        }
        resp = requests.get(self.url + 'person/search', headers=headers, params=parameters)
        return resp.status_code
