
from django.db import models

class UploadedDataset(models.Model):
    file = models.FileField(upload_to='datasets/')
    upload_time = models.DateTimeField(auto_now_add=True)

