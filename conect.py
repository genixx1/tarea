import pymysql

# Configuración de conexión a Railway (reemplaza con tus datos)
config = {
    "host": "ballast.proxy.rlwy.net",
    "user": "root",
    "password": "dOxYiCxcomajhBOKzLbcbsiVFqXNanjN",
    "database": "railway",
    "port": 32320
}

def main():
    try:
        # Conexión
        conn = pymysql.connect(**config)
        cursor = conn.cursor()
        print("Conectado a la base de datos Railway")

        # Crear tabla genero
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS genero (
            id_genero INT AUTO_INCREMENT PRIMARY KEY,
            nom_genero VARCHAR(20) NOT NULL
        )
        """)

        # Crear tabla peliculas
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS peliculas (
            id_pelicula INT AUTO_INCREMENT PRIMARY KEY,
            nom_pelicula VARCHAR(35) NOT NULL,
            dura_pelicula DECIMAL(3,1),
            doblado CHAR(1),
            comentario_pelicula VARCHAR(1000),
            genero_id_genero INT,
            FOREIGN KEY (genero_id_genero) REFERENCES genero(id_genero)
        )
        """)

        print("Tablas listas")

        # Insertar géneros de ejemplo
        generos = [("Acción",), ("Comedia",), ("Drama",)]
        cursor.executemany("INSERT INTO genero (nom_genero) VALUES (%s)", generos)
        conn.commit()
        print("Géneros insertados")

        # Insertar películas de ejemplo
        peliculas = [
            ("Matrix", 2.5, "S", "Clásico de ciencia ficción", 1),
            ("Shrek", 1.5, "S", "Animación divertida", 2),
            ("Titanic", 3.0, "N", "Romance y drama", 3)
        ]
        cursor.executemany("""
            INSERT INTO peliculas (nom_pelicula, dura_pelicula, doblado, comentario_pelicula, genero_id_genero)
            VALUES (%s, %s, %s, %s, %s)
        """, peliculas)
        conn.commit()
        print("Películas insertadas")

        # Consultar y mostrar los géneros
        cursor.execute("SELECT * FROM genero")
        print("\nTabla genero:")
        for row in cursor.fetchall():
            print(row)

        # Consultar y mostrar las películas
        cursor.execute("SELECT * FROM peliculas")
        print("\nTabla peliculas:")
        for row in cursor.fetchall():
            print(row)

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()
        print("Conexión cerrada")


if __name__ == "__main__":
    main()
