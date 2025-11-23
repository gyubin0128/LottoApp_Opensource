from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('buy/', views.buy_auto_lotto, name='buy_auto_lotto'),
    path('draw/', views.draw_lotto, name='draw_lotto'),
    path('results/', views.check_results, name='check_results'),
]