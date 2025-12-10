# 1. Вказуємо базовий образ (Python 3.12, версія slim — легка та швидка)
FROM python:3.12-slim

# 2. Створюємо робочу папку всередині контейнера і переходимо в неї
WORKDIR /Shevchuk_Project

# 3. Копіюємо файл requirements.txt у контейнер
COPY requirements.txt .

# 4. Встановлюємо бібліотеки (googletrans, deep-translator, langdetect)
# --no-cache-dir зменшує розмір образу
RUN pip install --no-cache-dir -r requirements.txt

# 5. Копіюємо всі інші файли проекту в контейнер
COPY . .

# 6. Вказуємо команду, яка запуститься автоматично при старті контейнера
# (Згідно із завданням, це має бути демонстрація другого модуля — gtrans3.py)
CMD ["python", "gtrans3.py"]