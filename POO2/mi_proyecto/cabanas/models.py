from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator, EmailValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
import re


# Validadores personalizados
def validate_rut(rut):
    """Valida formato y dígito verificador del RUT chileno"""
    rut = rut.replace(".", "").replace("-", "").upper()
    if len(rut) < 8 or len(rut) > 9:
        raise ValidationError("RUT debe tener entre 8 y 9 caracteres")
    
    rut_num = rut[:-1]
    dv = rut[-1]
    
    if not rut_num.isdigit():
        raise ValidationError("RUT contiene caracteres no válidos")
    
    # Calcular dígito verificador
    sum_val = 0
    multiplier = 2
    for digit in reversed(rut_num):
        sum_val += int(digit) * multiplier
        multiplier = 2 if multiplier == 7 else multiplier + 1
    
    remainder = sum_val % 11
    calculated_dv = str(11 - remainder) if remainder < 2 else 'K' if remainder == 2 else str(11 - remainder)
    
    if dv != calculated_dv:
        raise ValidationError("Dígito verificador del RUT es incorrecto")

def validate_chilean_phone(phone):
    """Valida formato de teléfono chileno"""
    phone = phone.replace(" ", "").replace("-", "").replace("+", "")
    if not (len(phone) == 9 and phone.startswith('9') or len(phone) == 11 and phone.startswith('569')):
        raise ValidationError("Teléfono debe tener formato 9XXXXXXXX o 569XXXXXXXX")


class Client(models.Model):
    """Modelo para clientes"""
    name = models.CharField('Nombre', max_length=50)
    last_name_p = models.CharField('Apellido Paterno', max_length=50)
    last_name_m = models.CharField('Apellido Materno', max_length=50)
    rut = models.CharField('RUT', max_length=12, unique=True, validators=[validate_rut])
    email = models.EmailField('Email', unique=True)
    phone = models.CharField('Teléfono', max_length=15, validators=[validate_chilean_phone])
    address = models.CharField('Dirección', max_length=200)
    username = models.CharField('Usuario', max_length=50, unique=True)
    password = models.CharField('Contraseña', max_length=255)
    active = models.BooleanField('Activo', default=True)
    created_at = models.DateTimeField('Creado', auto_now_add=True)
    updated_at = models.DateTimeField('Actualizado', auto_now=True)

    class Meta:
        db_table = 'clients'
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return f"{self.name} {self.last_name_p} {self.last_name_m}"

    @property
    def full_name(self):
        return f"{self.name} {self.last_name_p} {self.last_name_m}"


class Collaborator(models.Model):
    """Modelo para colaboradores"""
    ROLE_CHOICES = [
        ('admin', 'Administrador'),
        ('employee', 'Empleado'),
    ]

    name = models.CharField('Nombre', max_length=50)
    last_name_p = models.CharField('Apellido Paterno', max_length=50)
    last_name_m = models.CharField('Apellido Materno', max_length=50)
    rut = models.CharField('RUT', max_length=12, unique=True, validators=[validate_rut])
    email = models.EmailField('Email', unique=True)
    phone = models.CharField('Teléfono', max_length=15, validators=[validate_chilean_phone])
    username = models.CharField('Usuario', max_length=50, unique=True)
    password = models.CharField('Contraseña', max_length=255)
    role = models.CharField('Rol', max_length=20, choices=ROLE_CHOICES, default='employee')
    active = models.BooleanField('Activo', default=True)
    created_at = models.DateTimeField('Creado', auto_now_add=True)
    updated_at = models.DateTimeField('Actualizado', auto_now=True)

    class Meta:
        db_table = 'collaborators'
        verbose_name = 'Colaborador'
        verbose_name_plural = 'Colaboradores'

    def __str__(self):
        return f"{self.name} {self.last_name_p} {self.last_name_m}"

    @property
    def full_name(self):
        return f"{self.name} {self.last_name_p} {self.last_name_m}"


class Cabin(models.Model):
    """Modelo para cabañas"""
    STATUS_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('OCUPADA', 'Ocupada'),
        ('MANTENIMIENTO', 'En Mantenimiento'),
        ('LIMPIEZA', 'En Limpieza'),
    ]

    capacity = models.PositiveIntegerField('Capacidad')
    price_per_night = models.DecimalField('Precio por Noche', max_digits=10, decimal_places=2)
    status = models.CharField('Estado', max_length=20, choices=STATUS_CHOICES, default='DISPONIBLE')
    description = models.TextField('Descripción', blank=True, null=True)
    amenities = models.TextField('Comodidades', blank=True, null=True)
    created_at = models.DateTimeField('Creado', auto_now_add=True)
    updated_at = models.DateTimeField('Actualizado', auto_now=True)

    class Meta:
        db_table = 'cabins'
        verbose_name = 'Cabaña'
        verbose_name_plural = 'Cabañas'

    def __str__(self):
        return f"Cabaña {self.id} - {self.capacity} personas"

    @property
    def is_available(self):
        return self.status == 'DISPONIBLE'

    def check_availability(self, check_in_date, check_out_date):
        """Verifica disponibilidad en fechas específicas"""
        from django.db.models import Q
        conflicting_reservations = self.reservation_set.filter(
            Q(status__in=['PENDIENTE', 'CONFIRMADA']) &
            ~(Q(check_out_date__lte=check_in_date) | Q(check_in_date__gte=check_out_date))
        )
        return not conflicting_reservations.exists()


class Reservation(models.Model):
    """Modelo para reservas"""
    STATUS_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('CONFIRMADA', 'Confirmada'),
        ('CANCELADA', 'Cancelada'),
        ('COMPLETADA', 'Completada'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name='Cliente')
    cabin = models.ForeignKey(Cabin, on_delete=models.CASCADE, verbose_name='Cabaña')
    collaborator = models.ForeignKey(Collaborator, on_delete=models.SET_NULL, 
                                   null=True, blank=True, verbose_name='Colaborador')
    check_in_date = models.DateField('Fecha de Ingreso')
    check_out_date = models.DateField('Fecha de Salida')
    guests = models.PositiveIntegerField('Número de Huéspedes')
    nights = models.PositiveIntegerField('Noches')
    price_per_night = models.DecimalField('Precio por Noche', max_digits=10, decimal_places=2)
    subtotal = models.DecimalField('Subtotal', max_digits=10, decimal_places=2)
    tax = models.DecimalField('Impuesto', max_digits=10, decimal_places=2)
    total = models.DecimalField('Total', max_digits=10, decimal_places=2)
    status = models.CharField('Estado', max_length=20, choices=STATUS_CHOICES, default='PENDIENTE')
    created_at = models.DateTimeField('Creado', auto_now_add=True)
    updated_at = models.DateTimeField('Actualizado', auto_now=True)

    class Meta:
        db_table = 'reservations'
        verbose_name = 'Reserva'
        verbose_name_plural = 'Reservas'

    def __str__(self):
        return f"Reserva {self.id} - {self.client.full_name} - Cabaña {self.cabin.id}"

    def save(self, *args, **kwargs):
        # Calcular automáticamente noches, subtotal, impuesto y total
        if self.check_in_date and self.check_out_date:
            self.nights = (self.check_out_date - self.check_in_date).days
            self.subtotal = self.price_per_night * self.nights
            self.tax = self.subtotal * Decimal('0.19')  # IVA 19%
            self.total = self.subtotal + self.tax
        super().save(*args, **kwargs)


class Payment(models.Model):
    """Modelo para pagos"""
    PAYMENT_METHOD_CHOICES = [
        ('EFECTIVO', 'Efectivo'),
        ('TARJETA_DEBITO', 'Tarjeta de Débito'),
        ('TARJETA_CREDITO', 'Tarjeta de Crédito'),
        ('TRANSFERENCIA', 'Transferencia'),
        ('CHEQUE', 'Cheque'),
    ]

    STATUS_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('COMPLETADO', 'Completado'),
        ('FALLIDO', 'Fallido'),
    ]

    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, verbose_name='Reserva')
    payment_method = models.CharField('Método de Pago', max_length=20, choices=PAYMENT_METHOD_CHOICES)
    amount = models.DecimalField('Monto', max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField('Fecha de Pago', auto_now_add=True)
    status = models.CharField('Estado', max_length=20, choices=STATUS_CHOICES, default='COMPLETADO')
    transaction_reference = models.CharField('Referencia', max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'payments'
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'

    def __str__(self):
        return f"Pago {self.id} - {self.reservation.client.full_name} - ${self.amount}"


class Receipt(models.Model):
    """Modelo para boletas"""
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, verbose_name='Reserva')
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, verbose_name='Pago')
    business_name = models.CharField('Razón Social', max_length=200, default='Cabañas Rupert Ltda.')
    issue_date = models.DateTimeField('Fecha de Emisión', auto_now_add=True)
    payment_method = models.CharField('Método de Pago', max_length=50)
    client_name = models.CharField('Cliente', max_length=200)
    cabin_id = models.PositiveIntegerField('ID Cabaña')
    collaborator_id = models.PositiveIntegerField('ID Colaborador', null=True, blank=True)
    check_in_date = models.DateField('Fecha de Ingreso')
    check_out_date = models.DateField('Fecha de Salida')
    nights = models.PositiveIntegerField('Noches')
    guests = models.PositiveIntegerField('Huéspedes')
    price_per_night = models.DecimalField('Precio por Noche', max_digits=10, decimal_places=2)
    subtotal = models.DecimalField('Subtotal', max_digits=10, decimal_places=2)
    tax = models.DecimalField('IVA 19%', max_digits=10, decimal_places=2)
    total = models.DecimalField('Total', max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'receipts'
        verbose_name = 'Boleta'
        verbose_name_plural = 'Boletas'

    def __str__(self):
        return f"Boleta {self.id} - {self.client_name}"
