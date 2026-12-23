from django.urls import path
from .views import MyReportsListView, MyReportDetailView

urlpatterns = [
    path('', MyReportsListView.as_view(), name='reports_list'),
    path('<uuid:pk>/', MyReportDetailView.as_view(), name='report_detail'),
]