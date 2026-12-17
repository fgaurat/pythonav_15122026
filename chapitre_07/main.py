
from customer_dao import CustomerDAO

def main():
    dao = CustomerDAO("chapitre_07/customers.db")

    customers = dao.findAll()
    # print(list(customers))
    for c in customers:
        print(c.first_name,c.last_name)

if __name__ == '__main__':
    main()