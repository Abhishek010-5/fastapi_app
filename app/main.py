from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from . import models
from .database import engine
from .routers import post, user, auth, vote


# models.Base.metadata.create_all(bind=engine)
app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentilas=True,
    allow_methods=["*"],
    all_headers=["*"]
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
async def root():
    return {"message": "Hellow World"}

# if __name__ == "__main__":
# uvicorn.run(app, host="0.0.0.0", port=8000) 6:10
