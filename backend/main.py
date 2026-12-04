from fastapi import FastAPI, status

app = FastAPI()


@app.get("/api/health")
def health():
    return {"status": status.HTTP_200_OK}
