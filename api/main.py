from fastapi import FastAPI
from app.api.routes import router as api_router
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="Order Management API",
    description="API for managing orders and inventory",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )