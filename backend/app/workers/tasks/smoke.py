from app.workers.celery_app import celery_app


@celery_app.task(name="talemitra.smoke.ping")
def ping() -> dict[str, str]:
    """Verify task registration, execution and result delivery without AI calls."""
    return {"status": "ok"}
