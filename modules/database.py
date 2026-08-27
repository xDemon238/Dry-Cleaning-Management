import sqlite3
import os

DATABASE_PATH = 'dry_cleaning.db'


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    if not os.path.exists(DATABASE_PATH):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('PRAGMA foreign_keys = ON')

        cursor.execute('''CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                client TEXT,      
                phone TEXT        
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                client TEXT,              
                phone TEXT,               
                order_date TEXT,          
                completion_date TEXT,     
                status TEXT,              
                total_price REAL,         
                details_id TEXT           
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS details (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id TEXT,         
                client_id TEXT,        
                worker_id TEXT,        
                service_id TEXT,       
                service_quantity TEXT, 
                total_price REAL,      
                description TEXT       
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS workers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,        
                position TEXT,    
                phone TEXT        
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS services (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                service_name TEXT,         
                description TEXT,          
                price REAL                 
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS orders_info (
                client TEXT,           
                phone TEXT,            
                worker TEXT,           
                service_count TEXT,    
                order_date TEXT        
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS services_info (
                service_name TEXT,       
                client TEXT,             
                worker TEXT,             
                service_id TEXT,         
                order_date TEXT          
            )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS workers_info (
                name TEXT,              
                phone TEXT,             
                position TEXT,          
                all_orders TEXT,        
                order_date TEXT         
            )''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS sync_orders_to_orders_info
               AFTER UPDATE ON orders
               FOR EACH ROW
               BEGIN
                   UPDATE orders_info 
                   SET client = NEW.client, phone = NEW.phone, order_date = NEW.order_date
                   WHERE (client = OLD.client OR OLD.client IS NULL)
                     AND (phone = OLD.phone OR OLD.phone IS NULL)
                     AND (order_date = OLD.order_date OR OLD.order_date IS NULL);
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS sync_details_to_orders
               AFTER UPDATE ON details
               FOR EACH ROW
               BEGIN
                   UPDATE orders
                   SET total_price = NEW.total_price
                   WHERE id = OLD.order_id;
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS sync_workers_to_workers_info
               AFTER UPDATE ON workers
               FOR EACH ROW
               BEGIN
                   UPDATE workers_info
                   SET name = NEW.name, position = NEW.position
                   WHERE (name = OLD.name OR OLD.name IS NULL)
                     AND (position = OLD.position OR OLD.position IS NULL);
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS sync_services_to_services_info
               AFTER UPDATE ON services
               FOR EACH ROW
               BEGIN
                   UPDATE services_info
                   SET service_name = NEW.service_name
                   WHERE service_name = OLD.service_name OR OLD.service_name IS NULL;
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS delete_orders_from_orders_info
               AFTER DELETE ON orders
               FOR EACH ROW
               BEGIN
                   DELETE FROM orders_info
                   WHERE (client = OLD.client OR OLD.client IS NULL)
                     AND (phone = OLD.phone OR OLD.phone IS NULL)
                     AND (order_date = OLD.order_date OR OLD.order_date IS NULL);
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS delete_details_from_orders
               AFTER DELETE ON details
               FOR EACH ROW
               BEGIN
                   DELETE FROM orders
                   WHERE id = OLD.order_id;
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS delete_workers_from_workers_info
               AFTER DELETE ON workers
               FOR EACH ROW
               BEGIN
                   DELETE FROM workers_info
                   WHERE (name = OLD.name OR OLD.name IS NULL)
                     AND (position = OLD.position OR OLD.position IS NULL);
               END;
               ''')

        cursor.execute('''
               CREATE TRIGGER IF NOT EXISTS delete_services_from_services_info
               AFTER DELETE ON services
               FOR EACH ROW
               BEGIN
                   DELETE FROM services_info
                   WHERE service_name = OLD.service_name OR OLD.service_name IS NULL;
               END;
               ''')

        conn.commit()
        conn.close()
