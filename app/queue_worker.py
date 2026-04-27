import asyncio
import json
import httpx

queue = asyncio.Queue()

OLLAMA_URL = "http://localhost:11434/api/generate"

async def worker():
    while True:
        request_id, prompt, future = await queue.get()

        print(f"[REQ {request_id}] worker started")
        print(f"[REQ {request_id}] remaining queue size: {queue.qsize()}")

        try:
            full_text = ""

            async with httpx.AsyncClient(timeout=None) as client:
                async with client.stream(
                    "POST",
                    OLLAMA_URL,
                    json={
                        "model": "gemma4:e4b",
                        "prompt": prompt,
                        "stream": True
                    },
                ) as response:

                    async for line in response.aiter_lines():
                        if line:
                            data = json.loads(line)
                            full_text += data.get("response", "")

                            if data.get("done", False):
                                break

            print(f"[REQ {request_id}] worker finished")
            future.set_result(full_text)

        except Exception as e:
            print(f"[REQ {request_id}] worker error: {e}")
            future.set_result(f"ERROR: {str(e)}")

        queue.task_done()