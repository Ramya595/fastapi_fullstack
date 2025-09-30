from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    print("Message:Welcome to Fastapi")

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello {name}!"}