from django.contrib import admin
from .models import Student
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    search_fields = ['roll_no', 'name']
    list_display = ['name', 'roll_no', 'marks']
    list_filter = ['roll_no', 'name', 'updated_at']


admin.site.register(Student, StudentAdmin)
