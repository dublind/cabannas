# Configuración simple para credenciales de prueba
# Este archivo contiene las credenciales predeterminadas para testing

DEMO_CREDENTIALS = {
    'clients': [
        {'username': 'pmartinez', 'password': 'cliente123', 'name': 'Pedro Martínez'},
        {'username': 'afernandez', 'password': 'cliente456', 'name': 'Ana Fernández'},
    ],
    'collaborators': [
        {'username': 'jgonzalez', 'password': 'admin123', 'name': 'Juan González', 'role': 'admin'},
        {'username': 'mrodriguez', 'password': 'emp123', 'name': 'María Rodríguez', 'role': 'employee'},
    ],
    'admin': {
        'username': 'admin',
        'password': 'admin123'
    }
}

# Configuración de cabañas
CABIN_CONFIG = {
    'total_cabins': 8,
    'default_tax_rate': 0.19,  # 19% IVA
    'min_stay_days': 1,
    'max_stay_days': 30,
    'check_in_time': '15:00',
    'check_out_time': '11:00'
}

# Mensajes del sistema
SYSTEM_MESSAGES = {
    'login_success': 'Bienvenido al sistema',
    'login_failed': 'Credenciales incorrectas',
    'registration_success': 'Cuenta creada exitosamente',
    'reservation_success': 'Reserva creada exitosamente',
    'payment_success': 'Pago procesado exitosamente'
}