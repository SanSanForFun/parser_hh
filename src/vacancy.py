class Vacancy:
    """ Класс для работы с вакансиями """

    __slots__ = ('name', 'alternate_url', 'salary_from', 'salary_to', 'requirement')

    def __init__(self, name, alternate_url, salary_from, salary_to, requirement):
        self.name = name
        self.alternate_url = alternate_url
        self.salary_from = salary_from
        self.salary_to = salary_to
        self.requirement = requirement

    def __str__(self):
        return (f'Наименование вакансии: {self.name}\n'
                f'Ссылка на вакансию: {self.alternate_url}\n'
                f'Зарплата: от {self.salary_from} до {self.salary_to}\n'
                f'Краткое описание: {self.requirement}\n')

    def __lt__(self, other):
        return self.salary_from < other.salary_from

    @staticmethod
    def __validate_salary(salary):
        if not salary:  # Если salary == None
            return 0, 0
        salary_from = salary.get('from') or 0
        salary_to = salary.get('to') or 0
        return salary_from, salary_to

    @classmethod
    def from_hh_dict(cls, vacancies_data):

        vacancies_list = []
        for vacancy_data in vacancies_data:
            salary = vacancy_data.get('salary')
            salary_from, salary_to = cls.__validate_salary(salary)

            vacancy_instance = cls(
                vacancy_data['name'],
                vacancy_data['alternate_url'],
                salary_from,
                salary_to,
                vacancy_data['snippet']['requirement']
            )

            vacancies_list.append(vacancy_instance)

        return vacancies_list

    def to_dict(self):
        return {'name': self.name,
                'alternate_url': self.alternate_url,
                'salary_from': self.salary_from,
                'salary_to': self.salary_to,
                'requirement': self.requirement}
