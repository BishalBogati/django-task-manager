from django.contrib import admin

from tasks.models import Task
admin.site.register(Task)

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title','status','user','created_at')
    list_filter = ('status')
    search_fields = ('title')
