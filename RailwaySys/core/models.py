from django.db import models

# Create your models here.
# core/models.py
from django.db import models
from django.utils import timezone
from datetime import timedelta


class Employee(models.Model):
    # 员工基本信息
    employee_id = models.CharField(max_length=20, unique=True, verbose_name="工号")
    name = models.CharField(max_length=50, verbose_name="姓名")
    department = models.CharField(max_length=50, verbose_name="部门")
    position = models.CharField(max_length=50, verbose_name="职位")
    hire_date = models.DateField(verbose_name="入职日期")

    def __str__(self):
        return f"{self.name} ({self.employee_id})"

    # 定义一个方法，专门获取该员工最近3个月的事故
    def recent_accidents(self):
        three_months_ago = timezone.now().date() - timedelta(days=90)
        return self.accident_set.filter(date__gte=three_months_ago).order_by('-date')

    class Meta:
        verbose_name = "员工档案"
        verbose_name_plural = verbose_name


class Accident(models.Model):
    # 事故记录，通过外键关联到员工
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="涉事员工")
    date = models.DateField(verbose_name="事故日期")
    type = models.CharField(max_length=50, choices=[
        ('违章', '违章操作'),
        ('迟到', '迟到早退'),
        ('事故', '安全事故'),
        ('其他', '其他')
    ], verbose_name="类型")
    description = models.TextField(verbose_name="详细描述")

    def __str__(self):
        return f"{self.employee.name} - {self.date}"

    class Meta:
        verbose_name = "事故记录"
        verbose_name_plural = verbose_name