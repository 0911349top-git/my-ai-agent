from getpass import getpass
from gigachat import GigaChat

credentials = getpass("Вставьте ключ авторизации: ")

# Подключаемся к модели один раз
with GigaChat(credentials=credentials, verify_ssl_certs=False, model="GigaChat-2") as client:
    
    # Выполняем цикл 2 раза (для первого и второго запроса)
    for i in range(1, 3):
        print(f"\n--- ЗАПРОС №{i} ---")
        
        # Вводим вопрос
        text = input(f"Введите вопрос модели №{i}: ")
        
        # Формируем запрос
        prompt = text + " Ответь не более чем в 5 предложениях."
        
        # Отправляем запрос модели
        response = client.chat.create(prompt)
        answer = response.messages[0].content[0].text.strip()
        
        # Формируем имя файла : answer_1.txt или answer_2.txt
        filename = f"answer_{i}.txt"
        
        # Сохраняем в файл
        with open(filename, "w", encoding="utf-8") as file:
            file.write(text + "\n")
            file.write("Ответ:\n")
            file.write(answer + "\n")
            
        # Выводим результат в консоль
        print(answer)
        print(f"Результат сохранён в файл {filename}")