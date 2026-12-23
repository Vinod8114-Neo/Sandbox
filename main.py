from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="Hello World API",
    description="My first FastAPI application",
    version="1.0.0"
)

# GET API
@app.get(
    "/",
    summary="getHelloMessage",
    description="Returns a welcome message"
)
def get_message():
    return {
        "message": "Hello Vinod, Good afternoon(V1.0.0.1)!!!"
    }