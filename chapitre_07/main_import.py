import csv
from pprint import pprint
import sqlite3


def main():

    with sqlite3.connect("chapitre_07/customers.db") as con:
        sql = "INSERT INTO customers_tbl(first_name,last_name,email,gender,ip_address) VALUES(?,?,?,?,?)"
        # Context Manager
        with open('chapitre_07/MOCK_DATA.csv', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                del row['id']
                con.execute(sql,list(row.values()))




if __name__ == '__main__':
    main()