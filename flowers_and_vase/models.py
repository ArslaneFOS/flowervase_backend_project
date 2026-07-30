from django.db import models
from colorfield.fields import ColorField

# Create your models here.
class Flower(models.Model):
    name = models.CharField(max_length=100)
    color = ColorField(default='#FF0000')
    # x and y positions for the flower in the vase
    x_position = models.FloatField()
    y_position = models.FloatField()

    sprite_center_x = models.FloatField()
    sprite_center_y = models.FloatField()

    width = models.FloatField(default=100.0)
    height = models.FloatField(default=100.0)
    z_index = models.IntegerField(default=0)

    sprite = models.ImageField(upload_to='flowers/')
    particle_sprite = models.ImageField(upload_to='particles/')

    flip_horizontal = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Vase(models.Model):
    name = models.CharField(max_length=100)
    sprite_center_x = models.FloatField()
    sprite_center_y = models.FloatField()
    sprite = models.ImageField(upload_to='vases/')
    width = models.FloatField(default=100.0)
    height = models.FloatField(default=100.0)

    def __str__(self):
        return self.name