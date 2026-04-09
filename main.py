from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="File Downloader for Bazar Market", version="0.0.1")


@app.get('/health')
async def get_health():
    return JSONResponse({
        "success": True,
        "health": "ok",
        "version": "0.0.1"
    })