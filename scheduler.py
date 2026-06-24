from apscheduler.schedulers.blocking import BlockingScheduler

from send_email import (
    send_birthday_notifications
)

scheduler = BlockingScheduler()

scheduler.add_job(
    send_birthday_notifications,
    # trigger="cron",
    # hour=0,
    # minute=1
    trigger="interval", #buat demo aja
    minutes=1
)

print("Scheduler running...")

scheduler.start()