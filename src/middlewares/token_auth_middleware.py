from config.config import API_TOKEN
from main import app
from fastapi import Request
from fastapi.responses import JSONResponse


@app.middleware('http')
async def auth_api_token(request: Request, call_next):
    if request.headers.get("X-API-TOKEN") != API_TOKEN:
        return JSONResponse(content={"success": False, "message": "Invalid or missing API Token"})
    
    return call_next