from getpass import getpass
from gigachat import GigaChat

# Ввод ключа и вопроса (можно оставить вне try, чтобы ошибки ввода не перехватывались)
credentials = getpass("Вставьте ключ авторизации: ")
question = input("Введите вопрос модели: ")

prompt = question + " Ответь не более чем в 5 предложениях."

try:
    # Подключение и отправка запроса — внутри tryаыр

    with GigaChat(credentials=credentials, verify_ssl_certs=False, model="GigaChat-2") as client:
        response = client.chat.create(prompt)
        answer = response.messages[0].content[0].text.strip()
    
    # Если ошибки не было, выводим ответ
    print("=== ОТВЕТ МОДЕЛИ ===")
    print(answer)

except Exception as error:
    print("Не удалось получить ответ модели")
    print("Техническая причина:", error)
  