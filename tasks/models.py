from django.db import models

class Task(models.Model):
    título = models.CharField(max_length=200)
    feita = models.BooleanField(default=False)
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.título