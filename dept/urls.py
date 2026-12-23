from django.urls import path
from .views import *

urlpatterns = [
    path('debts/',DeptListCreateView.as_view(),name='dept_create'),
    path('debts/<int:pk>/',DeptUpdateDeleteView.as_view(),name='dept_delete'),
]
