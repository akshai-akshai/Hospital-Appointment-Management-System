from django.urls import path,include
from .import views

urlpatterns = [
    path('',views.index,name='index'),
    path('register',views.register,name='register'),
    path('login',views.login,name='login'),
    path('index_view',views.index_view,name='index_view'),
    path('admin_home',views.admin_home,name='admin_home'),
    path('user_home',views.user_home,name='user_home'),
    
    path('manage_users',views.manage_users,name='manage_users'),
    # path('admin_userview',views.admin_userview,name='admin_userview'),
    path('add_doctor',views.add_doctor,name='add_doctor'),
    path('manage_doctor',views.manage_doctor,name='manage_doctor'),
    path('book-appointment', views.book_appointment, name='book_appointment'),
    path('user_appointment',views.user_appointment,name='user_appointment'),
    path('admin_appointments',views.admin_appointments,name='admin_appointments'),
    path('user_profile',views.user_profile,name='user_profile'),
    path('update_profile',views.update_profile,name='update_profile'),
    path('user_doctor_list',views.user_doctor_list,name='user_doctor_list'),
    path('doctor_login',views.doctor_login,name='doctor_login'),
    path('doctor_home',views.doctor_home,name="doctor_home"),
    path('doctors/<str:specialization>/', views.doctors_by_specialization, name='doctors_by_specialization'),
    path('logout',views.logout,name='logout')


]
