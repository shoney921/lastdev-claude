from fastapi import APIRouter
from .endpoints import auth, users, posts, interview, cards, leaderboard

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(posts.router, prefix="/posts", tags=["posts"])
api_router.include_router(interview.router, prefix="/interview", tags=["interview"])
api_router.include_router(cards.router, prefix="/cards", tags=["cards"])
api_router.include_router(leaderboard.router, prefix="/leaderboard", tags=["leaderboard"])
