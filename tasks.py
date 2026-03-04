from celery_app import celery_app
import time

@celery_app.task(name = "tasks.procesar_robot")
def procesarRobot(data: dict) -> dict:
    time.sleep(5)
    return {
        "status": "ok",
        "recibido": data
    }

@celery_app.task(name="tasks.test_task")
def test_task(x, y):
    print("Worker ejecutando tarea")
    return x + y