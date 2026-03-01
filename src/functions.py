import random
import math

def chat_bot(message):

    response_dict = {
    "как дела": "У меня все хорошо, спасибо!",
    "что ты умеешь": "Я могу отвечать на простые вопросы",
    "сколько будет 2 плюс 2": "2+2=4"}

    random_responses = ["Интересный вопрос!", "Я подумаю над этим", "Давайте поговорим о чем-нибудь другом"]

    unknown_answer = "Извините, я не знаю как ответить на это"

    math_operations = {
        "плюс": lambda x, y: x + y,
        "минус": lambda x, y: x - y,
        "умножить": lambda x, y: x * y,
        "разделить": lambda x, y: x / y, #if y != 0 else "делить на ноль нельзя",
        "степень": lambda x, y: pow (x, y),
        "корень": lambda x: math.sqrt(x)
    }


    if "сколько будет" in message.lower(): 
        parts = message.lower().split()

        try:
            if "корень" in parts:
                index_root = parts.index("корень")
                num = float(parts[index_root + 1])
                return f"Результат: {math_operations['корень'](num):.2f}"
            else:
                num1 = int(parts[2])
                operation = parts[3]
                num2 = int(parts [4])

                if operation in math_operations:
                    return f"Результат: {math_operations [operation] (num1,num2)}"
                else:
                    raise ValueError("Такая операция не предусмотрена.")
        except (IndexError, ValueError) as err:
            return f"Ошибка: {err}. Пожалуйста, введите число"
        except ZeroDivisionError:
            return "Извините, деление на ноль недопустимо."

    response = response_dict.get(message.lower(), unknown_answer)

    if response == unknown_answer:
        response = random.choice(random_responses)
    return response