from fastapi import FastAPI
from app.api import auth, sweets, inventory

app = FastAPI(title="Sweet Shop Management API")

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(sweets.router, prefix="/api/sweets", tags=["sweets"])
app.include_router(inventory.router, prefix="/api", tags=["inventory"])

@app.get("/")
def root():
    return {"message": "Sweet Shop API"}