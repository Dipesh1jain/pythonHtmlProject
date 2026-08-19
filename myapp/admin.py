from django.contrib import admin
from .models import GameType, Game

# Register your models here to make them visible in the Django admin interface
admin.site.register(GameType)
admin.site.register(Game)

