from fastapi import FastAPI
from app.routes import post_route,like_route, follow_route, user_route

app = FastAPI()

app.include_router(post_route.router)
app.include_router(user_route.router)
app.include_router(like_route.router)
app.include_router(follow_route.router)