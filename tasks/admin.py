from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display = ('id','title','user','completed')
    list_filter = ('completed','user')
    search_fields = ('title','description')

admin.site.register(Task, TaskAdmin)