from django.contrib import admin

from flowers_and_vase.models import Flower, Vase

# Register your models here.
# admin.site.register(Flower)
admin.site.register(Vase)

class FlowerAdmin(admin.ModelAdmin):
    list_display = ('name', 'color', 'x_position', 'y_position', 'sprite_center_x', 'sprite_center_y', 'width', 'height', 'z_index', 'flip_horizontal')
    list_filter = ('color',)
    search_fields = ('name',)

admin.site.register(Flower, FlowerAdmin)