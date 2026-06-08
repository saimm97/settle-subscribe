from celery import Celery
from celery.schedules import crontab

app = Celery('settlesubscribe', broker='pyamqp://', backend='redis://localhost')

# app = Celery('settlesubscribe', broker='redis://localhost:6379/0')

# app.conf.update(
#     result_backend='redis://localhost:6379/0',
#     beat_schedule={
#         'add-every-30-seconds': {
#             'task': 'tasks.add',
#             'schedule': 10.0, # run every 10 seconds
#             'args': (10, 10)
#         },
#         'multiply-at-noon': {
#             'task': 'tasks.multiply',
#             'schedule': crontab(hour='12', minute='6'),
#             'args': (4, 5)
#         }
#     },
#     include=['tasks']
# )
# app = Celery('settlesubscribe', broker='redis://localhost:6379/0')

# app.conf.update(
#     result_backend='redis://localhost:6379/0',
#     beat_schedule={
#         'add-every-30-seconds': {
#             'task': 'tasks.add',
#             'schedule': 10.0, # run every 10 seconds
#             'args': (10, 10)
#         },
#         'multiply-at-noon': {
#             'task': 'tasks.multiply',
#             'schedule': crontab(hour='12', minute='6'),
#             'args': (4, 5)
#         }
#     },
#     include=['tasks']
# )


@app.task 
def add(x, y):
  return x + y

@app.task
def multiply(x, y):
    return x * y

if __name__ == '__main__':
    app.start()