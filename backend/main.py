from fastapi import FastAPI, status

app = FastAPI()


@app.get("/")
def health():
    return {"status": status.HTTP_200_OK}
