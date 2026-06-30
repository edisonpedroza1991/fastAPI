from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def leer_raiz():
    return {"mensaje": "Hello, this is my first API"}

@app.get("/status")
def leer_status():
    return {"status": "working"}

@app.get("/saludo/{nombre}")
def saludar(nombre):
    return {"mensaje": f"Hola, {nombre}"}