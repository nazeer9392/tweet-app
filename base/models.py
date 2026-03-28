from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now
from django.conf import settings
# Create your models here.
class Tweet(models.Model):
    # id=models.IntegerField(primary_key=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    image=models.ImageField(upload_to='Tweet/')
    twt=models.CharField( max_length=50)
    posted_at=models.DateTimeField(default=now)
    def __str__(self):
        return self.twt
