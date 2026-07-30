from django.urls import path
from .views import health_check, OrderListView, CustomerReportSummaryView

urlpatterns = [
    path('health/', health_check, name='health_check'),
    path('orders/', OrderListView.as_view(), name='order_list'),
    path('reports/summary/', CustomerReportSummaryView.as_view(), name='report_summary'),
]
