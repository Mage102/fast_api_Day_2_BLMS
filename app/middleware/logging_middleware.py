import time
import logging
import uuid
from fastapi import Request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("lms")

async def logging_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start = time.time()

    logger.info(f"[{request_id}] Incoming {request.method} {request.url}")

    response = await call_next(request)

    duration = round((time.time() - start) * 1000, 2)

    logger.info(
        f"[{request_id}] Completed {response.status_code} in {duration}ms"
    )

    return response