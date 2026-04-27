import asyncio
import uuid
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.schemas import AskRequest
from app.queue_worker import queue

router = APIRouter()

@router.post("/ask")
async def ask(req: AskRequest):

    async def event_stream():
        request_id = str(uuid.uuid4())[:8]

        yield f"data: queued request_id={request_id}\n\n"

        loop = asyncio.get_event_loop()
        future = loop.create_future()

        print(f"[REQ {request_id}] received")
        print(f"[REQ {request_id}] queue size before put: {queue.qsize()}")

        await queue.put((request_id, req.prompt, future))

        print(f"[REQ {request_id}] queued")
        print(f"[REQ {request_id}] queue size after put: {queue.qsize()}")

        result = await future

        yield f"data: {result}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")