from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "irt-eval"}


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}
