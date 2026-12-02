from fastapi import FastAPI

app= FastAPI()

@app.get("/")
def greet():
    return "Server is running"