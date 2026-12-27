from app.workers.celery_app import celery_app
from app.workers.tasks.smoke import ping


def test_smoke_task_registration() -> None:
    assert ping.name == "talemitra.smoke.ping"
    assert ping.name in celery_app.tasks
    assert ping.apply().get() == {"status": "ok"}
