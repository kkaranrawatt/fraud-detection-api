from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('users/', views.get_users),
    path('users/<int:id>/', views.update_user),
    path('users/<int:id>/delete/', views.delete_user),
    path('predict/', views.predict_fraud),
    path('predictions/', views.get_predictions)
]