import asyncio
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.schemas import AskRequest
from app.queue_worker import queue

router = APIRouter()

@router.post("/ask")
async def ask(req: AskRequest):

    async def event_stream():
        # 상태 메시지
        for i in range(3):
            yield f"data: Processing {i}...\n\n"
            await asyncio.sleep(1)

        # Future 생성
        loop = asyncio.get_event_loop()
        future = loop.create_future()

        # 큐에 넣기
        await queue.put((req.prompt, future))

        # 결과 기다림
        result = await future

        yield f"data: {result}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")