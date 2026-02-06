def filter_vacancies(vacancies_list, filter_words):
    filtered = []

    for vacancy in vacancies_list:
        # Проверка по ключевым словам
        if filter_words:
            requirement = vacancy.requirement.lower() if vacancy.requirement else ""
            name = vacancy.name.lower()
            if not any(word.lower() in requirement or word.lower() in name for word in filter_words):
                continue

        # Если все проверки пройдены, добавляем вакансию в отфильтрованный список
        filtered.append(vacancy)

    return filtered


def get_vacancies_by_salary(vacancies_list, salary_range=None):
    # Разбор диапазона зарплат
    salary_min, salary_max = None, None
    if salary_range:
        try:
            salary_min, salary_max = map(int, map(str.strip, salary_range.split('-')))
        except ValueError:
            print("Некорректный формат диапазона зарплат. Пример: '100000 - 150000'")
            return vacancies_list  # Возвращаем исходный список, если диапазон некорректен

    # Фильтрация вакансий
    ranged_vacancies = []
    for vacancy in vacancies_list:
        if salary_min is not None and salary_max is not None:
            if not (salary_min <= vacancy.salary_from <= salary_max or salary_min <= vacancy.salary_to <= salary_max):
                continue  # Пропускаем вакансии вне диапазона зарплат
        ranged_vacancies.append(vacancy)

    return ranged_vacancies


def sort_vacancies(vacancies_list):
    return sorted(vacancies_list, key=lambda x: x.salary_from or 0)


def get_top_vacancies(vacancies_list, top_n):
    return vacancies_list[:top_n]


def print_vacancies(vacancies_list):
    if not vacancies_list:
        print("Нет доступных вакансий.")
        return

    for i, vacancy in enumerate(vacancies_list, start=1):
        print(f"{i}. {vacancy}")
