from fastapi import FastAPI
import asyncio
import os

from fastapi.middleware.cors import CORSMiddleware

from app.db.session import engine
from app.db.base import Base
from app.routers import admin

from app.routers import (
    auth,
    matches,
    predictions,
    analysis,
    coupons,
    bankroll,
    performance,
    live,
    backtest,
    model_metrics,
    odds_metrics,
    portfolio,
    live_prediction,
    dashboard,
    payment,
    analytics,
)

from app.workers.auto_settle_worker import auto_settle_loop
from app.workers.daily_prediction_worker import DailyPredictionWorker
from app.training.retraining_pipeline import RetrainingPipeline

from app.core.error_handler import global_exception_handler
from app.core.logger import logger


app = FastAPI(title="BetMind AI API")

# =========================
# DB INIT
# =========================
Base.metadata.create_all(bind=engine)

# =========================
# CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # test/staging için açık
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# ROUTERS
# =========================
app.include_router(auth.router)
app.include_router(matches.router)
app.include_router(predictions.router)
app.include_router(analysis.router)
app.include_router(coupons.router)
app.include_router(bankroll.router)
app.include_router(performance.router)
app.include_router(live.router)
app.include_router(backtest.router)
app.include_router(model_metrics.router)
app.include_router(odds_metrics.router)
app.include_router(portfolio.router)
app.include_router(live_prediction.router)
app.include_router(dashboard.router)
app.include_router(payment.router)
app.include_router(analytics.router)
app.include_router(admin.router)

# =========================
# WORKERS
# =========================
prediction_worker = DailyPredictionWorker()
retraining_pipeline = RetrainingPipeline()


def _track_task(coro, name: str) -> asyncio.Task:
    task = asyncio.create_task(coro)
    task.set_name(name)

    def _log_task_result(done_task: asyncio.Task) -> None:
        try:
            done_task.result()
        except asyncio.CancelledError:
            logger.warning("Worker cancelled: %s", name)
        except Exception as exc:
            logger.exception("Worker crashed: %s | error=%s", name, exc)

    task.add_done_callback(_log_task_result)
    return task


@app.on_event("startup")
async def start_workers():
    run_workers = os.getenv("RUN_WORKERS", "true").strip().lower() == "true"

    if not run_workers:
        logger.info("Workers disabled via RUN_WORKERS env")
        return

    logger.info("Starting BetMind workers")

    _track_task(auto_settle_loop(), "auto_settle_loop")
    _track_task(prediction_worker.loop(), "daily_prediction_worker")
    _track_task(retraining_pipeline.loop(), "retraining_pipeline")


# =========================
# ERROR HANDLER
# =========================
@app.exception_handler(Exception)
async def exception_handler(request, exc):
    return await global_exception_handler(request, exc)


# =========================
# HEALTH CHECK
# =========================
@app.get("/")
def root():
    logger.info("API health check")
    return {"status": "BetMind AI running"}