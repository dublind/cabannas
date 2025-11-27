"""
Utilidades migradas desde main.py para el sistema de gestión de cabañas
"""
import re
import logging
from datetime import date, datetime, timedelta
from decimal import Decimal
from django.db import connection
from django.core.exceptions import ValidationError
from .models import Client, Collaborator, Cabin, Reservation, Payment, Receipt


# Configuración de logging
logger = logging.getLogger('cabanas')


def validate_rut_format(rut):
    """Valida formato y dígito verificador del RUT chileno"""
    rut = rut.replace(".", "").replace("-", "").upper()
    if len(rut) < 8 or len(rut) > 9:
        return False
    
    rut_num = rut[:-1]
    dv = rut[-1]
    
    if not rut_num.isdigit():
        return False
    
    # Calcular dígito verificador
    sum_val = 0
    multiplier = 2
    for digit in reversed(rut_num):
        sum_val += int(digit) * multiplier
        multiplier = 2 if multiplier == 7 else multiplier + 1
    
    remainder = sum_val % 11
    calculated_dv = str(11 - remainder) if remainder < 2 else 'K' if remainder == 2 else str(11 - remainder)
    
    return dv == calculated_dv


def validate_email_format(email):
    """Valida formato de email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_chilean_phone_format(phone):
    """Valida formato de teléfono chileno"""
    phone = phone.replace(" ", "").replace("-", "").replace("+", "")
    return len(phone) == 9 and phone.startswith('9') or len(phone) == 11 and phone.startswith('569')


def validate_date_format(date_str):
    """Valida formato de fecha DD/MM/YYYY"""
    try:
        datetime.strptime(date_str, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def validate_future_date(date_str):
    """Valida que la fecha sea futura"""
    try:
        date_obj = datetime.strptime(date_str, "%d/%m/%Y")
        return date_obj.date() > date.today()
    except ValueError:
        return False


def calculate_days_difference(start_date, end_date):
    """Calcula diferencia en días entre fechas"""
    try:
        if isinstance(start_date, str):
            start = datetime.strptime(start_date, "%d/%m/%Y")
        else:
            start = start_date
        
        if isinstance(end_date, str):
            end = datetime.strptime(end_date, "%d/%m/%Y")
        else:
            end = end_date
            
        return (end - start).days
    except (ValueError, TypeError):
        return 0


class CabinManager:
    """Gestor de cabañas migrado desde main.py"""
    
    @staticmethod
    def get_available_cabins(start_date, end_date, guests):
        """Obtener cabañas disponibles para fechas y número de huéspedes"""
        available_cabins = []
        
        for cabin in Cabin.objects.filter(capacity__gte=guests, status='DISPONIBLE'):
            if cabin.check_availability(start_date, end_date):
                available_cabins.append({
                    'id': cabin.id,
                    'capacity': cabin.capacity,
                    'price': cabin.price_per_night,
                    'status': cabin.status,
                    'description': cabin.description,
                    'amenities': cabin.amenities
                })
        
        return available_cabins
    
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
        except Exception as e:
            logger.error(f"Error al cambiar estado de cabaña: {e}")
            return "Error al cambiar estado de cabaña"


class ReservationManager:
    """Gestor de reservas migrado desde main.py"""
    
    @staticmethod
    def create_reservation(client_id, cabin_id, start_date, end_date, guests, collaborator_id=None):
        """Crear nueva reserva con validaciones completas"""
        try:
            # Obtener objetos
            client = Client.objects.get(id=client_id)
            cabin = Cabin.objects.get(id=cabin_id)
            collaborator = None
            if collaborator_id:
                collaborator = Collaborator.objects.get(id=collaborator_id)
            
            # Validar disponibilidad
            if not cabin.check_availability(start_date, end_date):
                return {"success": False, "message": "Cabaña no disponible en esas fechas"}
            
            # Calcular valores
            nights = (end_date - start_date).days
            if nights <= 0:
                return {"success": False, "message": "La fecha de salida debe ser posterior a la de ingreso"}
            
            subtotal = cabin.price_per_night * nights
            tax = subtotal * Decimal('0.19')
            total = subtotal + tax
            
            # Crear reserva
            reservation = Reservation.objects.create(
                client=client,
                cabin=cabin,
                collaborator=collaborator,
                check_in_date=start_date,
                check_out_date=end_date,
                guests=guests,
                nights=nights,
                price_per_night=cabin.price_per_night,
                subtotal=subtotal,
                tax=tax,
                total=total,
                status='PENDIENTE'
            )
            
            logger.info(f"Reserva {reservation.id} creada para cliente {client.full_name}")
            
            return {
                "success": True,
                "reservation": {
                    "id": reservation.id,
                    "client_name": client.full_name,
                    "cabin_id": cabin.id,
                    "start_date": start_date,
                    "end_date": end_date,
                    "guests": guests,
                    "nights": nights,
                    "price_per_night": cabin.price_per_night,
                    "subtotal": subtotal,
                    "tax": tax,
                    "total": total,
                    "status": "PENDIENTE"
                }
            }
            
        except (Client.DoesNotExist, Cabin.DoesNotExist, Collaborator.DoesNotExist) as e:
            return {"success": False, "message": f"Error: {e}"}
        except Exception as e:
            logger.error(f"Error al crear reserva: {e}")
            return {"success": False, "message": "Error interno al crear reserva"}


class PaymentManager:
    """Gestor de pagos migrado desde main.py"""
    
    PAYMENT_METHODS = {
        1: "EFECTIVO",
        2: "TARJETA_DEBITO", 
        3: "TARJETA_CREDITO",
        4: "TRANSFERENCIA",
        5: "CHEQUE"
    }
    
    @staticmethod
    def process_payment(reservation_id, payment_method, transaction_reference=None):
        """Procesar pago de reserva"""
        try:
            reservation = Reservation.objects.get(id=reservation_id)
            
            if payment_method not in PaymentManager.PAYMENT_METHODS:
                return {"success": False, "message": "Método de pago inválido"}
            
            method_name = PaymentManager.PAYMENT_METHODS[payment_method]
            
            # Validaciones específicas por método
            if not PaymentManager._validate_payment_method(method_name, reservation.total):
                return {"success": False, "message": f"Validación de {method_name} falló"}
            
            # Crear pago
            payment = Payment.objects.create(
                reservation=reservation,
                payment_method=method_name,
                amount=reservation.total,
                status='COMPLETADO',
                transaction_reference=transaction_reference
            )
            
            # Actualizar estado de reserva
            reservation.status = 'CONFIRMADA'
            reservation.save()
            
            # Generar boleta
            receipt = PaymentManager.generate_receipt(payment)
            
            logger.info(f"Pago {payment.id} procesado para reserva {reservation.id}")
            
            return {
                "success": True, 
                "payment": payment,
                "receipt": receipt,
                "message": "Pago procesado exitosamente"
            }
            
        except Reservation.DoesNotExist:
            return {"success": False, "message": "Reserva no encontrada"}
        except Exception as e:
            logger.error(f"Error al procesar pago: {e}")
            return {"success": False, "message": "Error interno al procesar pago"}
    
    @staticmethod
    def _validate_payment_method(method, amount):
        """Validar método de pago específico"""
        logger.info(f"Validando pago por {method} de ${amount}")
        
        # Simulaciones de validación
        if method == "EFECTIVO":
            return amount > 0
        elif method in ["TARJETA_DEBITO", "TARJETA_CREDITO"]:
            return True  # Simulación de validación de tarjeta
        elif method == "TRANSFERENCIA":
            return True  # Simulación de validación de transferencia
        elif method == "CHEQUE":
            return True  # Simulación de validación de cheque
        
        return False
    
    @staticmethod
    def generate_receipt(payment):
        """Generar boleta de pago"""
        reservation = payment.reservation
        
        receipt = Receipt.objects.create(
            reservation=reservation,
            payment=payment,
            payment_method=payment.payment_method,
            client_name=reservation.client.full_name,
            cabin_id=reservation.cabin.id,
            collaborator_id=reservation.collaborator.id if reservation.collaborator else None,
            check_in_date=reservation.check_in_date,
            check_out_date=reservation.check_out_date,
            nights=reservation.nights,
            guests=reservation.guests,
            price_per_night=reservation.price_per_night,
            subtotal=reservation.subtotal,
            tax=reservation.tax,
            total=reservation.total
        )
        
        logger.info(f"Boleta {receipt.id} generada para pago {payment.id}")
        return receipt


class AuthenticationManager:
    """Gestor de autenticación migrado desde main.py"""
    
    @staticmethod
    def validate_client_credentials(username, password):
        """Validar credenciales de cliente"""
        try:
            client = Client.objects.get(username__iexact=username, password=password, active=True)
            return True, client
        except Client.DoesNotExist:
            return False, None
        except Exception as e:
            logger.error(f"Error al validar cliente: {e}")
            return False, None
    
    @staticmethod
    def validate_collaborator_credentials(username, password):
        """Validar credenciales de colaborador"""
        try:
            collaborator = Collaborator.objects.get(username__iexact=username, password=password, active=True)
            return True, collaborator
        except Collaborator.DoesNotExist:
            return False, None
        except Exception as e:
            logger.error(f"Error al validar colaborador: {e}")
            return False, None
    
    @staticmethod
    def register_client(data):
        """Registrar nuevo cliente"""
        try:
            # Validaciones
            if not validate_rut_format(data['rut']):
                return {"success": False, "message": "RUT inválido"}
            
            if not validate_email_format(data['email']):
                return {"success": False, "message": "Email inválido"}
            
            if not validate_chilean_phone_format(data['phone']):
                return {"success": False, "message": "Teléfono inválido"}
            
            # Verificar que no exista
            if Client.objects.filter(rut=data['rut']).exists():
                return {"success": False, "message": "RUT ya registrado"}
            
            if Client.objects.filter(email=data['email']).exists():
                return {"success": False, "message": "Email ya registrado"}
            
            if Client.objects.filter(username=data['username']).exists():
                return {"success": False, "message": "Usuario ya existe"}
            
            # Crear cliente
            client = Client.objects.create(
                name=data['name'],
                last_name_p=data['last_name_p'],
                last_name_m=data['last_name_m'],
                rut=data['rut'],
                email=data['email'],
                phone=data['phone'],
                address=data['address'],
                username=data['username'],
                password=data['password']  # En producción se debería hashear
            )
            
            logger.info(f"Cliente {client.full_name} registrado con ID {client.id}")
            
            return {"success": True, "client": client, "message": "Cliente registrado exitosamente"}
            
        except Exception as e:
            logger.error(f"Error al registrar cliente: {e}")
            return {"success": False, "message": "Error interno al registrar cliente"}


class ReportManager:
    """Gestor de reportes"""
    
    @staticmethod
    def get_occupancy_report(start_date=None, end_date=None):
        """Reporte de ocupación de cabañas"""
        try:
            query = """
            SELECT 
                c.id,
                c.capacity,
                c.status,
                COUNT(r.id) as total_reservations,
                COALESCE(SUM(r.nights), 0) as total_nights_booked
            FROM cabins c
            LEFT JOIN reservations r ON c.id = r.cabin_id 
            WHERE r.status IN ('CONFIRMADA', 'COMPLETADA')
            """
            
            params = []
            if start_date and end_date:
                query += " AND r.check_in_date >= %s AND r.check_out_date <= %s"
                params.extend([start_date, end_date])
            
            query += " GROUP BY c.id, c.capacity, c.status ORDER BY c.id"
            
            with connection.cursor() as cursor:
                cursor.execute(query, params)
                rows = cursor.fetchall()
                
                columns = ['cabin_id', 'capacity', 'status', 'total_reservations', 'total_nights_booked']
                return [dict(zip(columns, row)) for row in rows]
                
        except Exception as e:
            logger.error(f"Error al generar reporte de ocupación: {e}")
            return []
    
    @staticmethod
    def get_income_report(year=None, month=None):
        """Reporte de ingresos"""
        try:
            query = """
            SELECT 
                YEAR(p.payment_date) as year,
                MONTH(p.payment_date) as month,
                COUNT(*) as total_payments,
                SUM(p.amount) as total_income
            FROM payments p
            WHERE p.status = 'COMPLETADO'
            """
            
            params = []
            if year:
                query += " AND YEAR(p.payment_date) = %s"
                params.append(year)
            if month:
                query += " AND MONTH(p.payment_date) = %s"
                params.append(month)
            
            query += " GROUP BY YEAR(p.payment_date), MONTH(p.payment_date) ORDER BY year DESC, month DESC"
            
            with connection.cursor() as cursor:
                cursor.execute(query, params)
                rows = cursor.fetchall()
                
                columns = ['year', 'month', 'total_payments', 'total_income']
                return [dict(zip(columns, row)) for row in rows]
                
        except Exception as e:
            logger.error(f"Error al generar reporte de ingresos: {e}")
            return []