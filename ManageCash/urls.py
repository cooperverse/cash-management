from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-cash/', views.add_cash, name='add_cash'),
    path('add-expense/', views.add_expense, name='add_expense'),
    path('delete-cash/<int:cash_id>/', views.delete_cash, name='delete_cash'),
    path('delete-expense/<int:expense_id>/', views.delete_expense, name='delete_expense'),
]

