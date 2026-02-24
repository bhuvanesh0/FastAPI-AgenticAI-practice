import time
from fastapi import Request


async def issue_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-process-time"] = f"{time.perf_counter() - start:.4f}s"
    return response
