from django.urls import path
from . import views

urlpatterns = [
    path('', views.player_list),
    path('add/', views.add_player),
    path('edit/<int:id>/', views.edit_player),
    path('delete/<int:id>/', views.delete_player),
]