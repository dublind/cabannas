from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.decorators import login_required
from datetime import datetime, date
from decimal import Decimal
import json

from .models import Client, Collaborator, Cabin, Reservation, Payment, Receipt
from .utils_optimized import (
    CabinManager, ReservationManager, PaymentManager, 
    AuthenticationManager
)


def home(request):
    """Página principal del sistema"""
    return render(request, 'cabanas/home.html')


def client_login(request):
    """Login de clientes"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        success, client = AuthenticationManager.validate_client_credentials(username, password)
        
        if success:
            request.session['client_id'] = client.id
            request.session['user_type'] = 'client'
            messages.success(request, f'Bienvenido, {client.full_name}')
            return redirect('client_dashboard')
        else:
            messages.error(request, 'Credenciales incorrectas')
    
    return render(request, 'cabanas/client_login.html')


def collaborator_login(request):
    """Login de colaboradores"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        success, collaborator = AuthenticationManager.validate_collaborator_credentials(username, password)
        
        if success:
            request.session['collaborator_id'] = collaborator.id
            request.session['user_type'] = 'collaborator'
            messages.success(request, f'Bienvenido, {collaborator.full_name}')
            return redirect('collaborator_dashboard')
        else:
            messages.error(request, 'Credenciales incorrectas')
    
    return render(request, 'cabanas/collaborator_login.html')


def client_register(request):
    """Registro de nuevos clientes con validación mejorada"""
    if request.method == 'POST':
        # Extraer datos del formulario
        data = {
            'name': request.POST.get('name', '').strip(),
            'last_name_p': request.POST.get('last_name_p', '').strip(),
            'last_name_m': request.POST.get('last_name_m', '').strip(),
            'rut': request.POST.get('rut', '').strip(),
            'email': request.POST.get('email', '').strip().lower(),
            'phone': request.POST.get('phone', '').strip(),
            'address': request.POST.get('address', '').strip(),
            'username': request.POST.get('username', '').strip().lower(),
            'password': request.POST.get('password', '')
        }
        
        # Validar que las contraseñas coincidan
        confirm_password = request.POST.get('confirm_password', '')
        if data['password'] != confirm_password:
            messages.error(request, 'Las contraseñas no coinciden')
            return render(request, 'cabanas/client_register.html', {'form_data': data})
        
        # Validar términos y condiciones
        if not request.POST.get('terms'):
            messages.error(request, 'Debes aceptar los términos y condiciones')
            return render(request, 'cabanas/client_register.html', {'form_data': data})
        
        # Intentar registrar al cliente
        result = AuthenticationManager.register_client(data)
        
        if result['success']:
            messages.success(request, '¡Cuenta creada exitosamente! Ya puedes iniciar sesión.')
            return render(request, 'cabanas/registration_success.html', {
                'client_name': result['client'].full_name
            })
        else:
            messages.error(request, result['message'])
            return render(request, 'cabanas/client_register.html', {'form_data': data})
    
    return render(request, 'cabanas/client_register.html')


def registration_success(request):
    """Página de confirmación de registro exitoso"""
    return render(request, 'cabanas/registration_success.html')


def client_dashboard(request):
    """Panel principal de cliente"""
    if 'client_id' not in request.session:
        return redirect('client_login')
    
    client = get_object_or_404(Client, id=request.session['client_id'])
    
    # Obtener reservas del cliente
    reservations = Reservation.objects.filter(client=client).order_by('-created_at')[:5]
    
    context = {
        'client': client,
        'reservations': reservations
    }
    return render(request, 'cabanas/client_dashboard.html', context)


def collaborator_dashboard(request):
    """Panel principal de colaborador"""
    if 'collaborator_id' not in request.session:
        return redirect('collaborator_login')
    
    collaborator = get_object_or_404(Collaborator, id=request.session['collaborator_id'])
    
    # Estadísticas para el dashboard
    total_reservations = Reservation.objects.count()
    pending_reservations = Reservation.objects.filter(status='PENDIENTE').count()
    available_cabins = Cabin.objects.filter(status='DISPONIBLE').count()
    
    context = {
        'collaborator': collaborator,
        'total_reservations': total_reservations,
        'pending_reservations': pending_reservations,
        'available_cabins': available_cabins
    }
    return render(request, 'cabanas/collaborator_dashboard.html', context)


def cabin_list(request):
    """Lista de cabañas disponibles"""
    cabins = Cabin.objects.all()
    
    # Filtros opcionales
    status_filter = request.GET.get('status')
    capacity_filter = request.GET.get('capacity')
    
    if status_filter:
        cabins = cabins.filter(status=status_filter)
    
    if capacity_filter:
        try:
            capacity = int(capacity_filter)
            cabins = cabins.filter(capacity__gte=capacity)
        except ValueError:
            pass
    
    context = {
        'cabins': cabins,
        'status_choices': Cabin.STATUS_CHOICES,
        'selected_status': status_filter,
        'selected_capacity': capacity_filter
    }
    return render(request, 'cabanas/cabin_list.html', context)


def check_availability(request):
    """Verificar disponibilidad de cabañas"""
    if request.method == 'POST':
        start_date_str = request.POST.get('start_date')
        end_date_str = request.POST.get('end_date')
        guests = int(request.POST.get('guests', 1))
        
        try:
            # Convertir fechas
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            
            # Validar fechas
            if start_date <= date.today():
                messages.error(request, 'La fecha de ingreso debe ser futura')
                return render(request, 'cabanas/check_availability.html')
            
            if end_date <= start_date:
                messages.error(request, 'La fecha de salida debe ser posterior a la de ingreso')
                return render(request, 'cabanas/check_availability.html')
            
            # Buscar cabañas disponibles
            available_cabins = CabinManager.get_available_cabins(start_date, end_date, guests)
            
            if not available_cabins:
                messages.warning(request, 'No hay cabañas disponibles para las fechas seleccionadas')
            
            context = {
                'available_cabins': available_cabins,
                'start_date': start_date,
                'end_date': end_date,
                'guests': guests,
                'nights': (end_date - start_date).days
            }
            return render(request, 'cabanas/availability_results.html', context)
            
        except ValueError:
            messages.error(request, 'Formato de fecha inválido')
    
    return render(request, 'cabanas/check_availability.html')


def make_reservation(request):
    """Crear nueva reserva"""
    if 'client_id' not in request.session:
        return redirect('client_login')
    
    if request.method == 'POST':
        try:
            client_id = request.session['client_id']
            cabin_id = int(request.POST.get('cabin_id'))
            start_date = datetime.strptime(request.POST.get('start_date'), '%Y-%m-%d').date()
            end_date = datetime.strptime(request.POST.get('end_date'), '%Y-%m-%d').date()
            guests = int(request.POST.get('guests'))
            
            result = ReservationManager.create_reservation(
                client_id, cabin_id, start_date, end_date, guests
            )
            
            if result['success']:
                reservation_id = result['reservation']['id']
                messages.success(request, 'Reserva creada exitosamente')
                return redirect('reservation_payment', reservation_id=reservation_id)
            else:
                messages.error(request, result['message'])
                
        except (ValueError, TypeError) as e:
            messages.error(request, 'Datos inválidos en la reserva')
    
    return redirect('check_availability')


def reservation_payment(request, reservation_id):
    """Procesar pago de reserva"""
    if 'client_id' not in request.session:
        return redirect('client_login')
    
    reservation = get_object_or_404(Reservation, id=reservation_id, client_id=request.session['client_id'])
    
    if request.method == 'POST':
        payment_method = int(request.POST.get('payment_method'))
        transaction_reference = request.POST.get('transaction_reference', '')
        
        result = PaymentManager.process_payment(reservation_id, payment_method, transaction_reference)
        
        if result['success']:
            messages.success(request, result['message'])
            return redirect('payment_success', payment_id=result['payment'].id)
        else:
            messages.error(request, result['message'])
    
    context = {
        'reservation': reservation,
        'payment_methods': PaymentManager.PAYMENT_METHODS
    }
    return render(request, 'cabanas/reservation_payment.html', context)


def payment_success(request, payment_id):
    """Página de confirmación de pago"""
    payment = get_object_or_404(Payment, id=payment_id)
    receipt = get_object_or_404(Receipt, payment=payment)
    
    context = {
        'payment': payment,
        'receipt': receipt,
        'reservation': payment.reservation
    }
    return render(request, 'cabanas/payment_success.html', context)


def manage_cabins(request):
    """Gestión de cabañas (solo colaboradores)"""
    if 'collaborator_id' not in request.session:
        return redirect('collaborator_login')
    
    cabins = Cabin.objects.all().order_by('id')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'change_status':
            cabin_id = request.POST.get('cabin_id')
            new_status = request.POST.get('new_status')
            
            result = CabinManager.change_cabin_status(cabin_id, new_status)
            messages.info(request, result)
            
            return redirect('manage_cabins')
    
    context = {
        'cabins': cabins,
        'status_choices': Cabin.STATUS_CHOICES
    }
    return render(request, 'cabanas/manage_cabins.html', context)


def manage_reservations(request):
    """Gestión de reservas (solo colaboradores)"""
    if 'collaborator_id' not in request.session:
        return redirect('collaborator_login')
    
    # Filtros
    status_filter = request.GET.get('status')
    date_filter = request.GET.get('date')
    
    reservations = Reservation.objects.all().order_by('-created_at')
    
    if status_filter:
        reservations = reservations.filter(status=status_filter)
    
    if date_filter:
        try:
            filter_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
            reservations = reservations.filter(check_in_date=filter_date)
        except ValueError:
            pass
    
    context = {
        'reservations': reservations,
        'status_choices': Reservation.STATUS_CHOICES,
        'selected_status': status_filter,
        'selected_date': date_filter
    }
    return render(request, 'cabanas/manage_reservations.html', context)


def reports(request):
    """Página de reportes (solo colaboradores)"""
    if 'collaborator_id' not in request.session:
        return redirect('collaborator_login')
    
    report_type = request.GET.get('type', 'occupancy')
    
    context = {}
    
    if report_type == 'occupancy':
        occupancy_data = ReportManager.get_occupancy_report()
        context['occupancy_data'] = occupancy_data
    
    elif report_type == 'income':
        year = request.GET.get('year')
        month = request.GET.get('month')
        
        try:
            if year:
                year = int(year)
            if month:
                month = int(month)
        except ValueError:
            year = month = None
        
        income_data = ReportManager.get_income_report(year, month)
        context['income_data'] = income_data
        context['selected_year'] = year
        context['selected_month'] = month
    
    context['report_type'] = report_type
    return render(request, 'cabanas/reports.html', context)


def client_profile(request):
    """Perfil del cliente"""
    if 'client_id' not in request.session:
        return redirect('client_login')
    
    client = get_object_or_404(Client, id=request.session['client_id'])
    
    if request.method == 'POST':
        # Actualizar datos del cliente
        client.name = request.POST.get('name', client.name)
        client.last_name_p = request.POST.get('last_name_p', client.last_name_p)
        client.last_name_m = request.POST.get('last_name_m', client.last_name_m)
        client.email = request.POST.get('email', client.email)
        client.phone = request.POST.get('phone', client.phone)
        client.address = request.POST.get('address', client.address)
        
        try:
            client.save()
            messages.success(request, 'Datos actualizados exitosamente')
        except Exception as e:
            messages.error(request, 'Error al actualizar datos')
    
    context = {
        'client': client
    }
    return render(request, 'cabanas/client_profile.html', context)


def my_reservations(request):
    """Reservas del cliente"""
    if 'client_id' not in request.session:
        return redirect('client_login')
    
    client = get_object_or_404(Client, id=request.session['client_id'])
    reservations = Reservation.objects.filter(client=client).order_by('-created_at')
    
    context = {
        'reservations': reservations
    }
    return render(request, 'cabanas/my_reservations.html', context)


def logout_view(request):
    """Cerrar sesión"""
    request.session.flush()
    messages.info(request, 'Sesión cerrada exitosamente')
    return redirect('home')


# API Views para AJAX
@csrf_exempt
def api_check_cabin_availability(request):
    """API para verificar disponibilidad de cabaña específica"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            cabin_id = data.get('cabin_id')
            start_date = datetime.strptime(data.get('start_date'), '%Y-%m-%d').date()
            end_date = datetime.strptime(data.get('end_date'), '%Y-%m-%d').date()
            
            cabin = Cabin.objects.get(id=cabin_id)
            available = cabin.check_availability(start_date, end_date)
            
            return JsonResponse({
                'available': available,
                'cabin_id': cabin_id,
                'price_per_night': float(cabin.price_per_night),
                'total_nights': (end_date - start_date).days,
                'total_price': float(cabin.price_per_night * (end_date - start_date).days)
            })
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Método no permitido'}, status=405)
