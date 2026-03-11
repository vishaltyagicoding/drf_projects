from django.contrib import admin
from blog.models import Blog, comment
# Register your models here.

admin.site.register(Blog)
admin.site.register(comment)