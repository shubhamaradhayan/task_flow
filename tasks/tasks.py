from celery import shared_task
from tasks.models.task_models import Task
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
import logging

logger = logging.getLogger(__name__)
import config
@shared_task
def test_task():
    logger.info("Celery working 🔥")

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=5)
def send_task_reminder(self, task_id):
    
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return
    if task.due_date <= timezone.now() - timedelta(minutes=1):
        logger.info(f"Skipping outdated task {task_id}")
        return
    updated = Task.objects.filter(id=task_id, reminder_sent=False).update(reminder_sent=True)
    if not updated :
        return "Already sent"
    # if task.reminder_sent:
    #     return "Already sent"
    # 🎯 Reminder logic
    logger.info(f"Reminder: {task.title} at {task.due_date}")
    try :
        send_mail(
            subject="Task Reminder",
            message=f"Reminder: {task.title}",
            from_email=config.EMAIL,
            recipient_list=[task.user.email],
            fail_silently=False
        )
        # task.reminder_sent = True
        # task.save()

        return "Reminder sent"
    except Exception as e:
        Task.objects.filter(id=task_id).update(reminder_sent=False)
        logger.error(f"Error sending reminder for task {task_id}: {str(e)}")
        raise e 