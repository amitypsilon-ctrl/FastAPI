from fastapi import FastAPI


app = FastAPI()


@app.get('/get_user')
def get_user():
    return{
        "message":"Hello Amit Kumar Patel"
    }