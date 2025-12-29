from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import json
import os
from run_spider import run_spider

app = FastAPI(title="Harga Emas API")

DATA_FILE = "emas.json"


@app.get("/scrape")
def scrape_emas():
    try:
        run_spider()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    if not os.path.exists(DATA_FILE):
        raise HTTPException(status_code=500, detail="Data not found")

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "status": "success",
        "count": len(data),
        "data": data
    }


@app.get("/prices")
def get_prices():
    if not os.path.exists(DATA_FILE):
        return JSONResponse(
            status_code=404,
            content={"error": "Data not available, run /scrape first"}
        )

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data
