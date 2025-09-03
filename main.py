from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()
origins = [
    "http://localhost:5173",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _create_json_res(data: list | dict):
    count = [len(data) if type(data) is list else 1]
    return JSONResponse(
        data,
        headers={
            "access-control-expose-headers": "x-total-count",
            "x-total-count": "3",
        },
    )


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/contacts")
async def list_contacts():
    return _create_json_res()
