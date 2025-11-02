from django.urls import path
from . import views

urlpatterns = [
    path('' , views.index, name='index'),
    path('<slug:pk>/' , views.detail, name='detail'),
]
