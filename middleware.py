import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next) -> Response:

        start_time = time.time()
        
        request_path = request.url.path
    
        response: Response = await call_next(request)

        execution_time_ms = (time.time() - start_time) * 1000
        
        status_code = response.status_code

        logger.info(
            f"{request.method} {request_path} - "
            f"Status: {status_code} - "
            f"Time: {execution_time_ms:.2f}ms"
        )
        return response
