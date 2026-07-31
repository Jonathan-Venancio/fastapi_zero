from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from fastapi_zero.schemas import Message, UserSchema, UserPublic

app = FastAPI()


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá, Mundo!'}


@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema):
    return user

''' exercicio da aula 2
@app.get('/ola', response_class=HTMLResponse)
def ola_mundo():
    return """
    <html>
        <head>
            <title> Meu Olá, Mundo em FastAPI</title>
        </head>
        <body>
            <h1>Olá, Mundo!!!</h1>
        </body>
    </html>"""
'''