from django.urls import path
from .views_public import (
    public_profile_view,
    public_report_view,
    public_conversation_view,
)

urlpatterns = [
    path('p/<uuid:token>/', public_profile_view, name='public_profile'),
    path('p/<uuid:token>/report/', public_report_view, name='public_report'),
    path('p/<uuid:token>/conversation/<uuid:report_id>/', public_conversation_view, name='public_conversation'),
]