from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.win_probability import router as win_probability_router
from app.routes.live import router as live_router
from app.routes.history import router as history_router
from app.routes.analytics import router as analytics_router
from app.routes.win_probability import router as win_router


app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(win_probability_router)
app.include_router(live_router)
app.include_router(history_router)
app.include_router(analytics_router)
app.include_router(win_router)
@app.get("/")
def root():
    return {"message": "Backend Running"}