import sqlite3

class CoffeeModel:
    def __init__(self, db_name='coffee.db'):
        self.db_name = db_name
        self.init_db()
    
    def init_db(self):
        conn = self.get_connection()
        # Убрал все комментарии из SQL запроса
        conn.execute('''
            CREATE TABLE IF NOT EXISTS coffee (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                type TEXT NOT NULL,
                price REAL NOT NULL,
                grams INTEGER NOT NULL,
                supply_date TEXT NOT NULL,
                expiration_date TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def get_all_coffee(self):
        conn = self.get_connection()
        cursor = conn.execute('SELECT * FROM coffee')
        coffees = cursor.fetchall()
        conn.close()
        return coffees
    
    def add_coffee(self, name, type, price, grams, supply_date, expiration_date):
        conn = self.get_connection()
        conn.execute('''
            INSERT INTO coffee (name, type, price, grams, supply_date, expiration_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, type, price, grams, supply_date, expiration_date))
        conn.commit()
        conn.close()
    
    def delete_coffee(self, coffee_id):
        conn = self.get_connection()
        conn.execute('DELETE FROM coffee WHERE id = ?', (coffee_id,))
        conn.commit()
        conn.close()