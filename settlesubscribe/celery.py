from celery import Celery

app = Celery('settlesubscribe', broker='redis://localhost:6379/0')
