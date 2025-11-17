from fastapi import FastAPI, status, HTTPException
# from datetime import datetime
# from typing import List, Optional, Dict
import logging

logger = logging.getLogger(__name__)

app = FastAPI(
    title = "PayIt App",
    version = "0.0.1",
    description = "market place..."
    )

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Hello world"
    }

