import sqlite3
from customer import Customer


# Data Access Object
class CustomerDAO:

    def __init__(self,db_path):
        self._con = sqlite3.connect(db_path)

    def __del__(self):
        self._con.close()

    def findAll(self):
        cur = self._con.cursor()
        res = cur.execute("SELECT * FROM customers_tbl")
        
        for row in res.fetchall():
            c = Customer(*row)
            yield c