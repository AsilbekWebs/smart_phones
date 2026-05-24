from django.urls import path
from . import views

urlpatterns = [
    path('', views.phone_list, name='phone_list'),
    path('phone/<int:pk>/', views.phone_detail, name='phone_detail'),
    path('phone/add/', views.phone_create, name='phone_create'),
    path('phone/edit/<int:pk>/', views.phone_update, name='phone_update'),
    path('phone/delete/<int:pk>/', views.phone_delete, name='phone_delete'),
]