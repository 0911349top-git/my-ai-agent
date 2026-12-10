from getpass import getpass
from gigachat import GigaChat

#  Ввод ключа и термина
credentials = getpass("Вставьте ключ авторизации: ")

text = input("Введите отзыв: ")

prompt = f"Определи тональность текста: {text}. Ответь только одним словом: положительный, нейтральный или отрицательный. Короткоо обьясни выбор."

# 2. Подключение
try:
    with GigaChat(credentials=credentials, verify_ssl_certs=False, model="GigaChat-2") as client:
        response = client.chat.create(prompt)
        answer = response.messages[0].content[0].text.strip()

    # Сохраняем ответ в TXT-файл
    filename = "answer_26_otzyv.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Термин: {text}\n")
        file.write("Ответ:\n")
        file.write(answer + "\n")

    print("=== ОТВЕТ МОДЕЛИ ===")
    print(answer)
    print(f"\nРезультат сохранён в файл {filename}")

except Exception as error:
    print("Не удалось получить ответ модели")
    print(f"Техническая причина: {type(error).__name__}: {error}")