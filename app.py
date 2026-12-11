from fastapi import FastAPI, HTTPException

app = FastAPI(title="Самовывоз")

STORES = {101, 205}


@app.get("/stores/{store_id}/pickup")
def get_pickup(store_id: int):
    if store_id not in STORES:
        raise HTTPException(status_code=404, detail="Магазин не найден")
    return {"pickup_available": True}
