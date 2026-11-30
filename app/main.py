from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import auth, comments, post, user, vote

app = FastAPI()


# allows my app to be reachable from different domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change later, not very safe
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
app.include_router(comments.router)


@app.get("/")
def root():
    return {"message": "Hello world!"}
