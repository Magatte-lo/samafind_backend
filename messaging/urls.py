from django.urls import path
from .views import MyConversationsListView, ConversationDetailView, PostMessageView

urlpatterns = [
    path('conversations/', MyConversationsListView.as_view(), name='conversations_list'),
    path('conversations/<uuid:pk>/', ConversationDetailView.as_view(), name='conversation_detail'),
    path('conversations/<uuid:pk>/messages/', PostMessageView.as_view(), name='post_message'),
]