from fastapi import FastAPI
from routes.auth_routes import router as auth_router
from routes.inventory_routes import router as inventory_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(inventory_router)

@app.get("/")
def home():
    return {"message": "User Auth + Inventory Demo"}
