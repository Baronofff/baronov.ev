import datetime
from typing import Optional

from fastapi import FastAPI

import uvicorn

app = FastAPI(docs_url="/docs", redoc_url=None)

@app.get('/')
def read_root() -> dict[str, str]:
    return {'Hello': 'baronov.ev'}

@app.get('/time')
def time():
    return datetime.datetime.now()

@app.get('/me')
def hello_author() -> dict[str, str]:
    return {'Hello': 'author'}

@app.get('/{name}')
def greetings(
        name: str, surname: str, age: Optional[int] = None
) -> dict[str, str]:
    return {'Hello': name.capitalize()}

if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
