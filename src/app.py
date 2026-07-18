from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def hello_world():
    try:
        conn = mysql.connector.connect(
            host='db',
            user='root',
            password='rootpassword',
            database='testdb'
        )
        if conn.is_connected():
            conn.close()
            return "<h1>Hola Mundo!</h1><p>Conexion a la base de datos MySQL Exitosa.</p>"
    except Exception as e:
        return f"<h1>Hola Mundo!</h1><p>Esperando conexion a BD... recarga en unos segundos.</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)