def send_email_notification(event):
    return {"status": "queued", "channel": "email", "event": event.device_id}
