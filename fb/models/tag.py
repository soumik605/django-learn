from django.db import models
import uuid

# Tags for posts
class Tag(models.Model):
  tag_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
  name = models.CharField(max_length=50, unique=True, db_index=True)

  def __str__(self):
      return self.name


