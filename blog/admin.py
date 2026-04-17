from django.contrib import admin

# Register your models here.
from .models import post, comment, category

admin.site.register(post)
admin.site.register(category)
admin.site.register(comment)