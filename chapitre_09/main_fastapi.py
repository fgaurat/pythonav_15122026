from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import json
from fastapi.encoders import jsonable_encoder

from customer_dao import CustomerDAO
from customer import Customer

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


# http://localhost:8000/items/12?q=fred
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.get("/customers")
def customers():
    dao = CustomerDAO('customers.db')
    customers = dao.findAll()
    return list(customers)


@app.post("/customers")
def save_customers(c:Customer):
    return c


@app.get("/customers/stream-array")
def customers_stream_array():
    dao = CustomerDAO('customers.db')

    def generate():
        yield "["
        first = True
        for customer in dao.findAll():
            if not first:
                yield ","
            yield json.dumps(jsonable_encoder(customer))
            first = False
        yield "]"

    return StreamingResponse(generate(), media_type="application/json")