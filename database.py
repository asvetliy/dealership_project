import sqlite3
from models import Car


class DealershipDB(object):
    DB_FILENAME = 'dealership.db'
    SAMPLE_CARS = [
        ("Toyota", "Camry", 2021, 24999.99, 15000),
        ("Honda", "Civic", 2020, 19500.00, 32000),
        ("Ford", "Mustang", 2019, 31750.50, 45000),
        ("Chevrolet", "Silverado", 2022, 42000.00, 8000),
        ("BMW", "3 Series", 2021, 45999.99, 12000),
        ("Tesla", "Model 3", 2023, 52000.00, 3000),
        ("Nissan", "Altima", 2018, 14800.00, 61000),
        ("Hyundai", "Tucson", 2022, 29500.00, 11000),
        ("Mazda", "CX-5", 2020, 26300.75, 27000),
        ("Volkswagen", "Jetta", 2019, 17999.00, 38000),
    ]

    def __init__(self):
        self._connection = None
        self._db_init()
        self._import_sample_cars()

    def _get_connection(self):
        return self._connection or sqlite3.connect(self.DB_FILENAME)

    def _db_init(self):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                make TEXT NOT NULL,
                model TEXT NOT NULL,
                year INTEGER NOT NULL,
                price REAL NOT NULL,
                mileage INTEGER NOT NULL
            )
        """)

        conn.commit()

    def _import_sample_cars(self):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM cars")
        count = cursor.fetchone()[0]

        if count > 0:
            return

        cursor.executemany(
        """
            INSERT INTO cars (make, model, year, price, mileage)
            VALUES (?, ?, ?, ?, ?)
            """, self.SAMPLE_CARS
        )

        conn.commit()

    def close(self):
        if isinstance(self._connection, sqlite3.Connection):
            self._connection.close()

    def add_car(self, car:Car):
        if not isinstance(car, Car):
            raise ValueError('Car arg should be an instance of Car model')

        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute(
        """
            INSERT INTO cars (make, model, year, price, mileage)
            VALUES (?, ?, ?, ?, ?)
            """, car.to_tuple()
        )

        car.id = cursor.lastrowid
        conn.commit()

    def get_all_cars(self):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM cars ORDER BY id")
        rows = cursor.fetchall()

        return [
            Car(id=row[0], make=row[1], model=row[2],
                year=row[3], price=row[4], mileage=row[5])
            for row in rows
        ]

    def get_car_by_id(self, car_id):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM cars WHERE id = ?", (car_id,))
        row = cursor.fetchone()

        if row is None:
            return None

        return Car(
            id=row[0],
            make=row[1],
            model=row[2],
            year=row[3],
            price=row[4],
            mileage=row[5],
        )

    def update_car(self, car):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
                UPDATE cars
                SET make    = ?,
                    model   = ?,
                    year    = ?,
                    price   = ?,
                    mileage = ?
                WHERE id = ?
                """, (*car.to_tuple(), car.id))

        conn.commit()

    def delete_car(self, car_id):
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM cars WHERE id = ?", (car_id, ))
        rows = cursor.rowcount

        conn.commit()

        return rows > 0

    def search_cars(self, keyword):
        conn = self._get_connection()
        cursor = conn.cursor()

        pattern = f"%{keyword.lower()}%"

        cursor.execute(
            """
                SELECT * FROM cars
                WHERE LOWER(make) LIKE ?
                OR LOWER(model) LIKE ?
                OR CAST(year AS TEXT) LIKE ?
                ORDER BY year DESC
            """, (pattern, pattern, pattern)
        )

        rows = cursor.fetchall()

        return [
            Car(id=row[0], make=row[1], model=row[2],
                year=row[3], price=row[4], mileage=row[5])
            for row in rows
        ]