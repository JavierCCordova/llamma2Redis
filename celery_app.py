from celery import Celery


celery_app = Celery(
    "worker",
    broker  =   "redis://IP_REDIS:6380/0",
    backend =   "redis://IP_REDIS:6380/1"
)

celery_app.conf.task_routes = {
    "tasks.*": {"queue": "default"}
}