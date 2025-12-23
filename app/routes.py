from flask import render_template, request, redirect, url_for
from app import app  # Импортируем объект app из файла app/__init__.py
from app.models import CoffeeModel  # Импортируем нашу модель из models.py

coffee_model = CoffeeModel()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/cofe')
def cofe():
    # Получаем ВСЕ кофе из базы данных через модель
    coffees = coffee_model.get_all_coffee()
    # Передаем список кофе в шаблон cofe.html
    return render_template('cofe.html', coffees=coffees)

# Обработка добавления нового кофе
@app.route('/cofe/add', methods=['POST'])
def add_coffee():
    # Получаем данные из формы
    name = request.form['name']
    type = request.form['type']
    price = request.form['price']
    grams = request.form['grams']
    supply_date = request.form['supply_date']
    expiration_date = request.form['expiration_date']
    
    # Передаем данные в модель для сохранения в базу
    coffee_model.add_coffee(name, type, price, grams, supply_date, expiration_date)
    
    # Перенаправляем обратно на страницу /cofe
    return redirect('/cofe')

# Удаление кофе
@app.route('/cofe/delete/<int:coffee_id>')
def delete_coffee(coffee_id):
    # Передаем ID кофе в модель для удаления
    coffee_model.delete_coffee(coffee_id)
    # Перенаправляем обратно на страницу /cofe
    return redirect('/cofe')