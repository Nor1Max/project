from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core import (
    AppError,
    AlreadyExistsError,
    NotFoundError,
    InvalidCredentialsError,
    InvalidTokenError,
    PickupPointNotActiveError,
    AddressRequiredError,
    CourierNotActiveError,
    InvalidStatusTransitionError,
    InvalidCourierAssignmentError
)


async def not_found_handler(request: Request, exc: NotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": exc.message})


async def already_exists_handler(request: Request, exc: AlreadyExistsError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": exc.message})


async def invalid_credentials_handler(request: Request, exc: InvalidCredentialsError) -> JSONResponse:
    return JSONResponse(status_code=401, content={"detail": exc.message})


async def invalid_token_handler(request: Request, exc: InvalidTokenError) -> JSONResponse:
    return JSONResponse(status_code=401, content={"detail": exc.message})


async def pickup_not_active_handler(request: Request, exc: PickupPointNotActiveError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": exc.message})


async def address_required_handler(request: Request, exc: AddressRequiredError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": exc.message})


async def courier_not_active_handler(request: Request, exc: CourierNotActiveError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": exc.message})


async def invalid_status_transition_handler(request: Request, exc: InvalidStatusTransitionError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": exc.message})


async def invalid_courier_assignment_handler(request: Request, exc: InvalidCourierAssignmentError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": exc.message})


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": exc.message})


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(NotFoundError, not_found_handler)
    app.add_exception_handler(AlreadyExistsError, already_exists_handler)
    app.add_exception_handler(InvalidCredentialsError, invalid_credentials_handler)
    app.add_exception_handler(InvalidTokenError, invalid_token_handler)
    app.add_exception_handler(PickupPointNotActiveError, pickup_not_active_handler)
    app.add_exception_handler(AddressRequiredError, address_required_handler)
    app.add_exception_handler(CourierNotActiveError, courier_not_active_handler)
    app.add_exception_handler(InvalidStatusTransitionError, invalid_status_transition_handler)
    app.add_exception_handler(InvalidCourierAssignmentError, invalid_courier_assignment_handler)
    app.add_exception_handler(AppError, app_error_handler)