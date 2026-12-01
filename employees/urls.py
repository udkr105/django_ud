from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('welcome/', views.WelcomeView.as_view(), name='welcome'),
    path('employee/<int:employee_id>/', views.get_employee, name='get_employee'),
    path('search/', views.search_employee, name='search_employee'),
    path('employee-details/', views.employee_details, name='employee_details'),
    path('employees/', views.employee_list, name='employee_list'),
    path('home/', views.home_page, name='home_page'),
    path('profile/', views.employee_profile, name='employee_profile'),
]