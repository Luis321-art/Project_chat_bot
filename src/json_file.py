
import json

DEFAULT_SETTINGS = {
        "language": "русский",
        "user_name": "Гость"
    }


def json_string (user_settings={}):


    # Копируем значения по умолчанию
    final_settings = DEFAULT_SETTINGS.copy()
    
    # Обновляем только те ключи, которые имеются в пользовательском словаре
    final_settings.update(user_settings)
    
    # Записываем итоговый словарь в файл settings.json
    with open('settings.json', 'w', encoding='utf-8') as file:
        json.dump(final_settings, file, ensure_ascii=False, indent=4)

'''
def json_string (n):
 
    DEFAULT_SETTINGS = {
            "language": "русский",
            "user_name": "Гость"
        }

    if n is None:
        data_to_save = DEFAULT_SETTINGS
    else:
        data_to_save = n

    # Запись полученных данных в файл settings.json
    with open('settings.json', 'w', encoding='utf-8') as file:
        json.dump(data_to_save, file, indent=4, ensure_ascii=False)

    with open('settings.json', 'r', encoding='utf-8') as file:
        loaded_dict = json.load(file)
  '''  


'''
# Пример использования функций
if __name__ == "__main__":
    # Сначала загружаем настройки при запуске программы
    settings = load_settings()

    # Отображаем текущие настройки
    print("Текущие настройки:", settings)

    # Пользователь поменял имя пользователя
    settings["user_name"] = "Алиса"
    save_settings(settings)

    # Загружаем настройки снова, чтобы убедиться, что они сохранились
    updated_settings = load_settings()
    print("Обновленные настройки:", updated_settings)
'''

    

'''
# Преобразование словаря Python в строку JSON
python_dict = {
    "имя": "Иван",
    "возраст": 30,
    "город": "Москва",
    "языки": ["Python", "JavaScript", "SQL"]
}
json_string = json.dumps(python_dict, indent=4, ensure_ascii=False)
print(json_string)

# Запись JSON в файл
with open('settings.json', 'w', encoding='utf-8') as file:
    json.dump(python_dict, file, indent=4, ensure_ascii=False)

# Чтение JSON из строки
json_str = '{"имя": "Иван", "возраст": 30}'
python_obj = json.loads(json_str)
print(python_obj["имя"])  # Вывод: Иван

# Чтение JSON из файла
with open('settings.json', 'r', encoding='utf-8') as file:
    loaded_dict = json.load(file)
    print(loaded_dict)
'''
