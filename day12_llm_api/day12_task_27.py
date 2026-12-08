from getpass import getpass
from gigachat import GigaChat

#  Ввод ключа и термина
credentials = getpass("Вставьте ключ авторизации: ")

text = input("Введите предложение: ")

prompt = (
    f"Перепиши следующую фразу в нейтральном деловом стиле. "
    f"Сохрани смысл, убери разговорные выражения и сленг. "
    f"Выведи только переработанный текст, без пояснений:\n\n"
    f"«{casual_phrase}»"
)

try:
    with GigaChat(credentials=credentials, verify_ssl_certs=False, model="GigaChat-2") as client:
        response = client.chat.create(prompt)
        answer = response.messages[0].content[0].text.strip()

    filename = "answer_27.txt"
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