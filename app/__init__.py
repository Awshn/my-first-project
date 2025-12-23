# app/__init__.py
from flask import Flask  # Импортируем класс Flask из библиотеки

# Создаем объект приложения Flask
# __name__ - это специальная переменная, которая содержит имя текущего модуля
app = Flask(__name__)

# Импортируем routes ПОСЛЕ создания app, чтобы избежать циклических импортов
from app import routes