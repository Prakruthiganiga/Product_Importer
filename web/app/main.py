from fastapi import FastAPI
from .api import router
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI(title="Product Importer")

app.include_router(router, prefix="/api")

static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")
