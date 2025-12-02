from django.db import models
# from django.contrib.postgres.fields import JSONField

class User(models.Model):
    full_name = models.CharField(max_length=150)
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    notifications = models.JSONField(
        default=list,
        help_text = "store last 5 important notifications for quick access"
    )

    def __str__(self):
        return self.username

class Report(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    file_name=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)

# {
#     "id": 123,
#     "title": "Critical System Alert",
#     "text": "Inverter 01 reported an over-voltage event.",
#     "status": "over_voltage",
#     "timestamp": "2025-11-27T13:50:00Z", # ISO 8601 format is best for dates
#     "priority": "critical"
# }