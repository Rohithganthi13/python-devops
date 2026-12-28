from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {"message": "Order Management API"}

@app.get("/health")
def health():
    return {"status": "OK"}

@app.get("/orders")
def orders():
    return [
        {"id": 1, "product": "Laptop", "price": 50000},
        {"id": 2, "product": "Phone", "price": 20000}
    ]