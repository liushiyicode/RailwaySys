from django.contrib import admin

# Register your models here.

# core/admin.py
from django.contrib import admin
from .models import Employee, Accident

class AccidentInline(admin.TabularInline):
    # 允许在员工详情页直接添加事故记录
    model = Accident
    extra = 1

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'name', 'department', 'position')
    search_fields = ('name', 'employee_id')
    inlines = [AccidentInline] # 关键：把事故表嵌入员工表

@admin.register(Accident)
class AccidentAdmin(admin.ModelAdmin):
    list_display = ('employee', 'date', 'type', 'description')
    list_filter = ('date', 'type')