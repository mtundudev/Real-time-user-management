from fastapi import FastAPI
from app.core.database import SessionLocal
from app.core.config import settings
from app.routers import user,auth,organization
from contextlib import asynccontextmanager
from app.services.roleseed import seed_admin,seed_role

@asynccontextmanager
async def lifespan(app:FastAPI):
    db=SessionLocal()
    try:
        seed_role(db)
        seed_admin(db)
    finally:
        db.close()
    yield


app=FastAPI(lifespan=lifespan,title=settings.APP_NAME,description=settings.APP_DESCRIPTION)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(organization.router)


@app.post("/health",tags=["Health"])
def halth():
    return{
        "status":"Ok",
        "message":"app is working"
    }