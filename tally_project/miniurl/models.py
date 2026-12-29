from django.db import models
from hashlib import md5
from django.contrib.auth.models import User

class Url(models.Model):
    full_url = models.CharField(unique=False, max_length=1000)
    short_url = models.CharField(unique=True, max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    count = models.IntegerField(blank=True, null = True)

    def __str__(self):
        # d = {'full_url' : self.full_url, 'short_url' : self.short_url}
        return 'Url {}'.format(self.id)

# Create your models here.
