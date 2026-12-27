from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "talemitra",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["app.workers.tasks.smoke"],
)
celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    broker_connection_retry_on_startup=True,
    task_track_started=True,
    result_expires=3600,
)
