def save_conversation(conversation, filename="conversation.txt"):
    try:
        with open(filename, 'w') as file:
            for line in conversation:
                file.write(line + '\n')
    except IOError as e:
        print(f"Ошибка при сохранении файла: {e}")

def load_conversation(filename="conversation.txt"):
    try:
        with open(filename, 'r') as file:
            return file. readlines()
    except FileNotFoundError:
        print("Файл не найден.")
        return[]



