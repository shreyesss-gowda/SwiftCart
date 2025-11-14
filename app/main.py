from fastapi import FastAPI
from app.routes import orders, users

app = FastAPI(title="SwiftCart Delivery API")

app.include_router(users.router)
app.include_router(orders.router)

@app.get("/")
def root():
    return {"message": "SwiftCart API running"}
