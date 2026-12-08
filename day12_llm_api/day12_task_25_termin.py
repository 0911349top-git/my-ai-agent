from getpass import getpass
from gigachat import GigaChat

#  Ввод ключа и термина
credentials = getpass("Вставьте ключ авторизации: ")
text = input("Введите IT-термин: ")

prompt = f"Объясни начинающему, что такое {text}. Ответь простыми словами, в 3–5 предложениях."

try:
    with GigaChat(credentials=credentials, verify_ssl_certs=False, model="GigaChat-2") as client:
        response = client.chat.create(prompt)
        answer = response.messages[0].content[0].text.strip()

    # Сохраняем ответ в TXT-файл
    filename = "answer_25_term.txt"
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