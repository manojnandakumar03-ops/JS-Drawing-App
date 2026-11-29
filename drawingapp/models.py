from django.db import models
class Drawing(models.Model):
    title = models.CharField(max_length=100, default="My Drawing")
    data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
