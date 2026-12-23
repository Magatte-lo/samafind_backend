from django.urls import path
from .views import MyNotificationsListView, MarkNotificationReadView, MarkAllReadView

urlpatterns = [
    path('', MyNotificationsListView.as_view(), name='notifications_list'),
    path('<uuid:pk>/read/', MarkNotificationReadView.as_view(), name='notification_read'),
    path('read-all/', MarkAllReadView.as_view(), name='notifications_read_all'),
]