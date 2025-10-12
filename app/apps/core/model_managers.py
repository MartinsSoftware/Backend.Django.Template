from django.utils import timezone
from django.db import models


class BaseModelManager(models.Manager):
    def delete(self, *args, **kwargs):
        self.get_queryset().update(deleted_at=timezone.now())
