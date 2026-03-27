from django.urls import path
from . import views

urlpatterns = [
    path('', views.form, name='form'),        # หน้าแรกเป็น form
    path('edit/<int:person_id>/', views.edit, name='edit'),
    path('delete/<int:person_id>/', views.delete, name='delete'),
]