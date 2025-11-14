from fastapi import APIRouter
import requests

router = APIRouter(prefix="/orders")

GOOGLE_API_KEY = "YOUR_KEY"

orders_db = []

@router.post("/create")
def create_order(pickup: str, drop: str):
    # Call Google Maps Distance API
    url = "https://maps.googleapis.com/maps/api/distancematrix/json"
    params = {
        "origins": pickup,
        "destinations": drop,
        "key": GOOGLE_API_KEY
    }

    res = requests.get(url, params=params).json()
    distance = res["rows"][0]["elements"][0]["distance"]["text"]

    order = {"id": len(orders_db)+1, "pickup": pickup, "drop": drop, "distance": distance}
    orders_db.append(order)
    return order
