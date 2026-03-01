from src.conditions import respond_to_greeting
from src.functions import chat_bot
from src.file_operations import save_conversation, load_conversation
from src.json_file import json_string

print("Привет! Добро пожаловать в чат-бот!")


# Пример использования функций
if __name__ == "__main__":

    user_name = input("Введите ваше имя: ")
    language = input("Выберите язык общения (например, русский): ")

# Формируем словарь с данными
    data = {
        "language": language,
        "user_name": user_name
    }

    settings=json_string(data)
    
'''
    # Сначала загружаем настройки при запуске программы
    settings = load_settings(data)

    # Отображаем текущие настройки
    print("Текущие настройки:", settings)

    # Загружаем настройки снова, чтобы убедиться, что они сохранились
    updated_settings = load_settings()
    print("Обновленные настройки:", updated_settings)
'''


conversation = load_conversation()

while True:

    user_input = input()

    if user_input.lower() == "выход":
        print("Чат-бот: До свидания!")
        save_conversation(conversation)
        break
    
    greetings_response = respond_to_greeting(user_input)

    if greetings_response!="Я тебя не понимаю!":
        response = greetings_response
    else:
        response = chat_bot(user_input)

    conversation.append(f"{user_name}: {user_input}")
    conversation.append(f"Чат-бот: {response}")

    print(f"Чат-бот: {response}")



