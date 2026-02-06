from unittest.mock import patch, MagicMock
from src.api_class import HeadHunterAPI


@patch('requests.get')
def test_api_connect(mock_get):
    """Тестирование успешного подключения к API"""

    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    with patch('builtins.print') as mock_print:
        HeadHunterAPI.api_connect(mock_get)

    mock_print.assert_called_once_with('Соединение установлено')


@patch('requests.get')
def test_get_vacancy(mock_get):
    """Тестирование успешного получения вакансий"""

    mock_response = MagicMock()
    mock_response.json.return_value = {
        'items': [
            {'name': 'Python Developer', 'alternate_url': 'https://example.com/vacancy1'},
            {'name': 'Data Scientist', 'alternate_url': 'https://example.com/vacancy2'}
        ]
    }
    mock_get.return_value = mock_response

    api = HeadHunterAPI()

    keyword = "Python"
    vacancies = api.get_vacancy(keyword)

    expected_vacancies = [
        {'name': 'Python Developer', 'alternate_url': 'https://example.com/vacancy1'},
        {'name': 'Data Scientist', 'alternate_url': 'https://example.com/vacancy2'}
    ]
    assert vacancies == expected_vacancies
