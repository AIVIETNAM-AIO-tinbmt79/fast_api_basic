import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logging.basicConfig(
    level= logging.INFO,
    format= "%(asctime)s | %(levelname)s | %(message)s",
    datefmt= "%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request : Request, call_next):
        start = time.time()
        logger.info(f"-> {request.method} {request.url.path}")

        response = await call_next(request)

        duration = round((time.time() - start)*1000, 2)
        logger.info(f"<- {response.status_code} {duration}ms")

        response.headers["X-Process-Time"] = f"{duration}ms"
        return response