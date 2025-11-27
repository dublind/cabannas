from django.urls import path
from . import views

urlpatterns = [
    # Páginas principales
    path('', views.home, name='home'),
    
    # Autenticación
    path('login/client/', views.client_login, name='client_login'),
    path('login/collaborator/', views.collaborator_login, name='collaborator_login'),
    path('register/', views.client_register, name='client_register'),
    path('register/success/', views.registration_success, name='registration_success'),
    path('logout/', views.logout_view, name='logout'),
    
    # Panel de clientes
    path('client/dashboard/', views.client_dashboard, name='client_dashboard'),
    path('client/profile/', views.client_profile, name='client_profile'),
    path('client/reservations/', views.my_reservations, name='my_reservations'),
    
    # Panel de colaboradores
    path('collaborator/dashboard/', views.collaborator_dashboard, name='collaborator_dashboard'),
    path('collaborator/cabins/', views.manage_cabins, name='manage_cabins'),
    path('collaborator/reservations/', views.manage_reservations, name='manage_reservations'),
    path('collaborator/reports/', views.reports, name='reports'),
    
    # Funcionalidades de reserva
    path('cabins/', views.cabin_list, name='cabin_list'),
    path('availability/', views.check_availability, name='check_availability'),
    path('reservation/new/', views.make_reservation, name='make_reservation'),
    path('reservation/<int:reservation_id>/payment/', views.reservation_payment, name='reservation_payment'),
    path('payment/<int:payment_id>/success/', views.payment_success, name='payment_success'),
    
    # API endpoints
    path('api/cabin/availability/', views.api_check_cabin_availability, name='api_cabin_availability'),
]