from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import AppException

def register_exception_handlers(app):

    @app.exception_handler(AppException)
    async def handle_app_exception(request, exc: AppException):
        return JSONResponse(
            status_code=400,
            content={"error": exc.message}
        )