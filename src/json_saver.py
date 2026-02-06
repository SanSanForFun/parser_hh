import json
from src.vacancy import Vacancy
from abc import ABC, abstractmethod
import os

class Saver(ABC):
    """ Абстрактный класс для записи в файл """

    def __init__(self, filename):
        self.filename = filename

    @abstractmethod
    def write_data(self, vacancies):
        pass

    @abstractmethod
    def get_data(self):
        pass

    @abstractmethod
    def del_data(self):
        pass


class JSONSaver(Saver):
    """Класс для записи в JSON-файл."""

    def __init__(self, filename):
        super().__init__(filename)

    def write_data(self, data):
        """ Сохраняет данные в JSON-файл. """
        # Преобразуем объекты Vacancy в словари, если они переданы как объекты
        if data and isinstance(data[0], Vacancy):
            data = [item.to_dict() for item in data]

        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            print(f"Данные успешно сохранены в файл: {self.filename}")
        except Exception as e:
            print(f"Ошибка при сохранении данных в файл: {e}")

    def get_data(self):
        """Получение данных из JSON-файла."""
        try:
            # Чтение данных из файла
            with open(self.filename, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"Файл {self.filename} не найден.")
            return []
        except json.JSONDecodeError:
            print(f"Файл {self.filename} содержит некорректные JSON-данные.")
            return []

    def del_data(self):
        """Удаление данных из файла."""
        try:
            # Удаление данных путем перезаписи файла пустой строкой
            with open(self.filename, 'w', encoding='utf-8') as file:
                file.write("")
            print(f"Данные успешно удалены из файла {self.filename}")
        except Exception as e:
            print(f"Ошибка при удалении данных из файла {self.filename}: {e}")
