from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('trigger/', views.trigger, name='trigger'),
    path('manifest.json', views.manifest, name='manifest'),
]