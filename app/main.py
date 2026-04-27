from fastapi import FastAPI
from app.routes import router
from app.queue_worker import worker
import asyncio

app = FastAPI()
app.include_router(router)

@app.on_event("startup")
async def startup():
    asyncio.create_task(worker())