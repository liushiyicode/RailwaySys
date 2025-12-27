from django.shortcuts import render
from django.db.models import Q, Count
from .models import Employee, Accident
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from dateutil.relativedelta import relativedelta
import json


@login_required
def search_view(request):
    # --- 1. 全局统计看板数据 ---
    today = timezone.now().date()
    first_day_of_month = today.replace(day=1)

    # 全段本月违章总数
    this_month_count = Accident.objects.filter(date__gte=first_day_of_month).count()

    # 全段安全生产天数
    last_accident = Accident.objects.order_by('-date').first()
    if last_accident:
        safe_days = (today - last_accident.date).days
        safe_days = max(0, safe_days)
    else:
        safe_days = 999

    # --- 2. 个人档案深度检索 ---
    query = request.GET.get('q')
    results_data = []

    if query:
        # 仅支持模糊匹配姓名或工号
        employees = Employee.objects.filter(
            Q(employee_id__icontains=query) | Q(name__icontains=query)
        )

        for emp in employees:
            # A. 提取近90天事故记录
            recent_accs = emp.recent_accidents()
            recent_count = recent_accs.count()

            # B. 风险等级自动判定
            if recent_count == 0:
                risk = {'text': '安全', 'color': 'success', 'level': '低风险'}
            elif recent_count == 1:
                risk = {'text': '警告', 'color': 'warning', 'level': '中风险'}
            else:
                risk = {'text': '危险', 'color': 'danger', 'level': '高风险'}

            # C. 个人历史违章构成 (饼图数据)
            personal_stats = Accident.objects.filter(employee=emp).values('type').annotate(value=Count('id'))
            chart_data = [{'name': item['type'], 'value': item['value']} for item in personal_stats]

            # D. 个人近6个月风险趋势 (折线图数据)
            trend_labels = []
            trend_values = []
            for i in range(5, -1, -1):
                target_month = today - relativedelta(months=i)
                trend_labels.append(target_month.strftime('%m月'))
                count = Accident.objects.filter(
                    employee=emp,
                    date__year=target_month.year,
                    date__month=target_month.month
                ).count()
                trend_values.append(count)

            # E. 组装数据包
            results_data.append({
                'info': emp,
                'recent_accidents': recent_accs,
                'risk': risk,
                'chart_json': json.dumps(chart_data),
                'trend_json': json.dumps({
                    'labels': trend_labels,
                    'values': trend_values
                })
            })

    context = {
        'results_data': results_data,
        'this_month_count': this_month_count,
        'safe_days': safe_days,
        'today': today,
        'query': query,
    }
    return render(request, 'search.html', context)