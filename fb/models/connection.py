from django.db import models
from .user import User

# Follow system
class Connection(models.Model):
  follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
  followed = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
  followed_at = models.DateTimeField(auto_now_add=True)

  class Meta:
      constraints = [
          models.UniqueConstraint(fields=["follower", "followed"], name="unique_follow")
      ]
      indexes = [
          models.Index(fields=['follower']),
          models.Index(fields=['followed']),
      ]
      verbose_name = "User Follower"
      verbose_name_plural = "User Followers"

  def __str__(self):
      return f"{self.follower.username} follows {self.followed.username}"
