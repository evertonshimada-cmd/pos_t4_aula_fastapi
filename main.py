from fastapi import Body, FastAPI

app = FastAPI()

@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}

    # Passando o número 1 e 2 na URL

@app.get("/soma/{numero1}/{numero2}")
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}

# Passando o número 1 e 2 no corpo da requisição

@app.post("/soma_formato2")
def soma_formato2(numero1: int = Body(...), numero2: int = Body(...)):
    total = numero1 + numero2
    return {"resultado": total}
