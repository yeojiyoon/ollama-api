import asyncio
import json
import httpx

queue = asyncio.Queue()

OLLAMA_URL = "http://localhost:11434/api/generate"

async def worker():
    while True:
        prompt, future = await queue.get()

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

            future.set_result(full_text)

        except Exception as e:
            future.set_result(f"ERROR: {str(e)}")

        queue.task_done()