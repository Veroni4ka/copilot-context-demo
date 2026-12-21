from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.errors import AppError
from app.routers import orders

app = FastAPI(title="Santa's Workshop Orders API")
app.include_router(orders.router)


@app.exception_handler(AppError)
async def handle_app_error(_: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"code": exc.code, "message": exc.message}},
    )


@app.get("/")
def north_pole_status() -> dict[str, str]:
    return {"message": "Ho ho ho! The workshop is open."}
