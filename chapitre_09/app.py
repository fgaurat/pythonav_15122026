from flask import Flask, render_template
from customer_dao import CustomerDAO
app = Flask(__name__)

@app.route("/hello/<name>")
def hello_world(name):
    return f"<p>Bonjour {name}!</p>"

@app.route("/")
def index():
    return "<h1>Index</h1>"

@app.route("/customers")
def customers():
    dao = CustomerDAO('customers.db')

    # html = ""

    # for customer in dao.findAll():
    #     html+=f"<li>{customer.first_name} {customer.last_name}</li>"

    # return html
    return render_template('customers.html',customers = dao.findAll())