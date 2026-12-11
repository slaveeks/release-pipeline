from fastapi import FastAPI, HTTPException

app = FastAPI(title="Самовывоз")

PICKUP_ETA_ENABLED_FOR = {205}
PICKUP_MINUTES = {101: 20, 205: 15}


@app.get("/stores/{store_id}/pickup")
def get_pickup(store_id: int):
    if store_id not in PICKUP_MINUTES:
        raise HTTPException(status_code=404, detail="Магазин не найден")

    result: dict[str, bool | int] = {"pickup_available": True}
    if store_id in PICKUP_ETA_ENABLED_FOR:
        result["ready_in_minutes"] = PICKUP_MINUTES[store_id]
    return result
