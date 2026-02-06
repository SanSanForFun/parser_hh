from abc import ABC, abstractmethod
import requests


class Default(ABC):

    @abstractmethod
    def api_connect(self):
        # Реализован метод подключения к API в абстрактном классе.
        pass

    @abstractmethod
    def get_vacancy(self, keyword):
        # Реализован метод получения вакансий отдельно в абстрактном классе.
        pass


class HeadHunterAPI(Default):

    def __init__(self):
        self.url = 'https://api.hh.ru/vacancies'
        self.__params = {'page': 0, 'per_page': 10, 'text': ''}

    def api_connect(self):
        response = requests.get(self.url)
        if response.status_code == 200:
            print('Соединение установлено')
        else:
            print('Не удалось обработать запрос')

    def get_vacancy(self, keyword):
        self.__params['text'] = keyword
        response = requests.get(self.url, params=self.__params)
        data = response.json()
        return data.get('items', [])
