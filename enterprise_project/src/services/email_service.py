import logging
from fastapi import BackgroundTasks

logger = logging.getLogger(__name__)

class EmailService:
    @staticmethod
    def send_welcome_email(email: str, full_name: str):
        # Stub for sending an email
        # In production, integrate with SendGrid, Amazon SES, etc.
        logger.info(f"Sending welcome email to {full_name} ({email})")

    @staticmethod
    async def schedule_welcome_email(background_tasks: BackgroundTasks, email: str, full_name: str):
        background_tasks.add_task(EmailService.send_welcome_email, email, full_name)

email_service = EmailService()
