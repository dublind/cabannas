"""
Utilidades optimizadas para el sistema de gestión de cabañas
"""
import re
import logging
from datetime import date, datetime
from decimal import Decimal
from django.db import connection
from .models import Client, Collaborator, Cabin, Reservation, Payment, Receipt

logger = logging.getLogger('cabanas')

# VALIDADORES PRINCIPALES
def validate_rut_format(rut):
    """Valida RUT chileno con dígito verificador"""
    rut = rut.replace(".", "").replace("-", "").upper()
    if len(rut) < 8 or len(rut) > 9 or not rut[:-1].isdigit():
        return False
    
    # Cálculo dígito verificador
    sum_val = 0
    multiplier = 2
    for digit in reversed(rut[:-1]):
        sum_val += int(digit) * multiplier
        multiplier = 2 if multiplier == 7 else multiplier + 1
    
    remainder = sum_val % 11
    calculated_dv = str(11 - remainder) if remainder < 2 else 'K' if remainder == 2 else str(11 - remainder)
    return rut[-1] == calculated_dv

def validate_email_format(email):
    """Valida formato de email"""
    return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email) is not None

def validate_chilean_phone_format(phone):
    """Valida teléfono chileno"""
    phone = phone.replace(" ", "").replace("-", "").replace("+", "")
    return (len(phone) == 9 and phone.startswith('9')) or (len(phone) == 11 and phone.startswith('569'))

# GESTORES PRINCIPALES
class CabinManager:
    """Gestor optimizado de cabañas"""
    
    @staticmethod
    def get_available_cabins(start_date, end_date, guests):
        """Obtener cabañas disponibles"""
        available = []
        for cabin in Cabin.objects.filter(capacity__gte=guests, status='DISPONIBLE'):
            if cabin.check_availability(start_date, end_date):
                available.append({
                    'id': cabin.id,
                    'capacity': cabin.capacity,
                    'price': cabin.price_per_night,
                    'description': cabin.description,
                    'amenities': cabin.amenities
                })
        return available
    
    @staticmethod
    def change_cabin_status(cabin_id, new_status):
        """Cambiar estado de cabaña"""
        try:
            cabin = Cabin.objects.get(id=cabin_id)
            old_status = cabin.status
            cabin.status = new_status
            cabin.save()
            logger.info(f"Cabaña {cabin_id} cambió de {old_status} a {new_status}")
            return f"Cabaña {cabin_id} cambió de {old_status} a {new_status}"
        except Cabin.DoesNotExist:
            return "Cabaña no encontrada"

class ReservationManager:
    """Gestor optimizado de reservas"""
    
    @staticmethod
    def create_reservation(client_id, cabin_id, start_date, end_date, guests, collaborator_id=None):
        """Crear nueva reserva"""
        try:
            client = Client.objects.get(id=client_id)
            cabin = Cabin.objects.get(id=cabin_id)
            collaborator = Collaborator.objects.get(id=collaborator_id) if collaborator_id else None
            
            if not cabin.check_availability(start_date, end_date):
                return {"success": False, "message": "Cabaña no disponible"}
            
            nights = (end_date - start_date).days
            if nights <= 0:
                return {"success": False, "message": "Fechas inválidas"}
            
            reservation = Reservation.objects.create(
                client=client, cabin=cabin, collaborator=collaborator,
                check_in_date=start_date, check_out_date=end_date,
                guests=guests, price_per_night=cabin.price_per_night
            )
            
            return {
                "success": True,
                "reservation": {
                    "id": reservation.id,
                    "total": reservation.total,
                    "nights": nights
                }
            }
        except Exception as e:
            logger.error(f"Error creando reserva: {e}")
            return {"success": False, "message": "Error al crear reserva"}

class PaymentManager:
    """Gestor optimizado de pagos"""
    
    PAYMENT_METHODS = {
        1: "EFECTIVO", 2: "TARJETA_DEBITO", 3: "TARJETA_CREDITO",
        4: "TRANSFERENCIA", 5: "CHEQUE"
    }
    
    @staticmethod
    def process_payment(reservation_id, payment_method, transaction_reference=None):
        """Procesar pago"""
        try:
            reservation = Reservation.objects.get(id=reservation_id)
            method_name = PaymentManager.PAYMENT_METHODS.get(payment_method)
            
            if not method_name:
                return {"success": False, "message": "Método de pago inválido"}
            
            payment = Payment.objects.create(
                reservation=reservation,
                payment_method=method_name,
                amount=reservation.total,
                transaction_reference=transaction_reference
            )
            
            reservation.status = 'CONFIRMADA'
            reservation.save()
            
            receipt = PaymentManager.generate_receipt(payment)
            
            return {"success": True, "payment": payment, "receipt": receipt}
        except Exception as e:
            logger.error(f"Error procesando pago: {e}")
            return {"success": False, "message": "Error al procesar pago"}
    
    @staticmethod
    def generate_receipt(payment):
        """Generar boleta"""
        reservation = payment.reservation
        return Receipt.objects.create(
            reservation=reservation, payment=payment,
            payment_method=payment.payment_method,
            client_name=reservation.client.full_name,
            cabin_id=reservation.cabin.id,
            collaborator_id=reservation.collaborator.id if reservation.collaborator else None,
            check_in_date=reservation.check_in_date,
            check_out_date=reservation.check_out_date,
            nights=reservation.nights, guests=reservation.guests,
            price_per_night=reservation.price_per_night,
            subtotal=reservation.subtotal, tax=reservation.tax,
            total=reservation.total
        )

class AuthenticationManager:
    """Gestor optimizado de autenticación"""
    
    @staticmethod
    def validate_client_credentials(username, password):
        """Validar credenciales de cliente"""
        try:
            client = Client.objects.get(username__iexact=username, password=password, active=True)
            return True, client
        except Client.DoesNotExist:
            return False, None
    
    @staticmethod
    def validate_collaborator_credentials(username, password):
        """Validar credenciales de colaborador"""
        try:
            collaborator = Collaborator.objects.get(username__iexact=username, password=password, active=True)
            return True, collaborator
        except Collaborator.DoesNotExist:
            return False, None
    
    @staticmethod
    def register_client(data):
        """Registrar nuevo cliente con validaciones"""
        # Validaciones básicas
        if not validate_rut_format(data['rut']):
            return {"success": False, "message": "RUT inválido"}
        
        if not validate_email_format(data['email']):
            return {"success": False, "message": "Email inválido"}
        
        if not validate_chilean_phone_format(data['phone']):
            return {"success": False, "message": "Teléfono inválido"}
        
        # Verificar duplicados
        if Client.objects.filter(rut=data['rut']).exists():
            return {"success": False, "message": "RUT ya registrado"}
        
        if Client.objects.filter(email=data['email']).exists():
            return {"success": False, "message": "Email ya registrado"}
        
        if Client.objects.filter(username=data['username']).exists():
            return {"success": False, "message": "Usuario ya existe"}
        
        # Crear cliente
        try:
            client = Client.objects.create(**data)
            logger.info(f"Cliente {client.full_name} registrado")
            return {"success": True, "client": client}
        except Exception as e:
            logger.error(f"Error registrando cliente: {e}")
            return {"success": False, "message": "Error al registrar cliente"}