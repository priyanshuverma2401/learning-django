from django.db import models
from django.utils import timezone
# Create your models here.
class chai_variety(models.Model):
  chai_type = [
    ('ML', 'Masala'),
    ('GR', 'Ginger'),
    ('GT', 'Green Tea'),
    ('PL', 'Plain'),
  ]
  name = models.CharField(max_length=100)
  image = models.ImageField(upload_to='chai_image/')
  dateAdded = models.DateField(default=timezone.now)
  type_chai = models.CharField(max_length=2, choices=chai_type)
  description = models.TextField(default='')
  price = models.IntegerField(default=0)

  def __str__(self):
    return self.name
