from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'state', 'city', 'pin_code', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
