from fastapi import FastAPI


app = FastAPI()


@app.get('/')
def home():
    return{
        "message":"Hello Amit Kumar Patel"
    }