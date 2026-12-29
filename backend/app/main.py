from fastapi import FastAPI
from app.core.config import settings
from app.routers import user,auth,seedrole


app=FastAPI(title=settings.APP_NAME,description=settings.APP_DESCRIPTION)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(seedrole.router)


@app.post("/health",tags=["Health"])
def halth():
    return{
        "status":"Ok",
        "message":"app is working"
    }