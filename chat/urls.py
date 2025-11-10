from django.urls import path

from . import views

urlpatterns = [
    path('fetch/group/<str:group_id>/', views.fetch_group_messages, name='fetch_group_messages'),
    path('fetch/direct/<int:user_id>/', views.fetch_direct_messages, name='fetch_direct_messages'),
    path('save/', views.save_message, name='save_message'),
]
