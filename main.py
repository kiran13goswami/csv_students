from fastapi import FastAPI
from routes import router   # ✅ correct

app = FastAPI(title="CSV FastAPI Project")

app.include_router(router)