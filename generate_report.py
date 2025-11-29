#!/usr/bin/env python3
"""
Generador de Reporte PDF para Sistema de Gestión de Cabañas Rupert
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Preformatted
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from datetime import datetime
import os

class CodeReportGenerator:
    def __init__(self, output_filename="Reporte_Sistema_Cabanas.pdf"):
        self.output_filename = output_filename
        self.doc = SimpleDocTemplate(
            output_filename,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50
        )
        self.story = []
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()

    def _setup_custom_styles(self):
        """Configurar estilos personalizados"""
        # Estilo para título principal
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=HexColor('#1a237e'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        # Estilo para subtítulos
        self.styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=HexColor('#283593'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))

        # Estilo para secciones
        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading3'],
            fontSize=14,
            textColor=HexColor('#3949ab'),
            spaceAfter=10,
            spaceBefore=10,
            fontName='Helvetica-Bold'
        ))

        # Estilo para código
        self.styles.add(ParagraphStyle(
            name='CustomCode',
            parent=self.styles['Code'],
            fontSize=8,
            fontName='Courier',
            leftIndent=20,
            rightIndent=20,
            spaceAfter=10,
            spaceBefore=10,
            backColor=HexColor('#f5f5f5'),
            borderWidth=1,
            borderColor=HexColor('#cccccc'),
            borderPadding=10
        ))

        # Estilo para texto normal
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=11,
            alignment=TA_JUSTIFY,
            spaceAfter=12,
            fontName='Helvetica'
        ))

    def add_cover_page(self):
        """Añadir página de portada"""
        self.story.append(Spacer(1, 2*inch))

        title = Paragraph(
            "REPORTE TÉCNICO<br/>SISTEMA DE GESTIÓN DE CABAÑAS RUPERT",
            self.styles['CustomTitle']
        )
        self.story.append(title)
        self.story.append(Spacer(1, 0.5*inch))

        subtitle = Paragraph(
            "Aplicación Web Django para Gestión de Reservas",
            self.styles['CustomHeading']
        )
        self.story.append(subtitle)
        self.story.append(Spacer(1, 1*inch))

        info = Paragraph(
            f"Fecha de generación: {datetime.now().strftime('%d/%m/%Y')}<br/>"
            "Tecnologías: Django 5.2.8, Python, SQLite<br/>"
            "Autor: Sistema automatizado de documentación",
            self.styles['CustomBody']
        )
        self.story.append(info)
        self.story.append(PageBreak())

    def add_index(self):
        """Añadir índice"""
        self.story.append(Paragraph("ÍNDICE DE CONTENIDOS", self.styles['CustomTitle']))
        self.story.append(Spacer(1, 0.3*inch))

        index_items = [
            "1. Introducción al Sistema",
            "2. Arquitectura del Proyecto",
            "3. Modelos de Datos (models.py)",
            "4. Vistas y Controladores (views.py)",
            "5. Rutas y URLs (urls.py)",
            "6. Utilidades Optimizadas (utils_optimized.py)",
            "7. Configuración (config.py y settings.py)",
            "8. Panel de Administración (admin.py)",
            "9. Población de Datos (populate_db.py)",
            "10. Conclusiones"
        ]

        for item in index_items:
            self.story.append(Paragraph(item, self.styles['CustomBody']))
            self.story.append(Spacer(1, 0.1*inch))

        self.story.append(PageBreak())

    def add_section_title(self, title):
        """Añadir título de sección"""
        self.story.append(Paragraph(title, self.styles['CustomHeading']))
        self.story.append(Spacer(1, 0.2*inch))

    def add_subsection_title(self, title):
        """Añadir subtítulo de sección"""
        self.story.append(Paragraph(title, self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.1*inch))

    def add_text(self, text):
        """Añadir párrafo de texto"""
        self.story.append(Paragraph(text, self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.15*inch))

    def add_code_block(self, code, max_lines=None):
        """Añadir bloque de código con formato"""
        if max_lines:
            lines = code.split('\n')
            if len(lines) > max_lines:
                code = '\n'.join(lines[:max_lines]) + f"\n... ({len(lines) - max_lines} líneas más)"

        # Dividir el código en chunks más pequeños si es muy largo
        code_lines = code.split('\n')
        chunk_size = 50  # líneas por chunk

        for i in range(0, len(code_lines), chunk_size):
            chunk = '\n'.join(code_lines[i:i+chunk_size])
            preformatted = Preformatted(chunk, self.styles['CustomCode'])
            self.story.append(preformatted)
            if i + chunk_size < len(code_lines):
                self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Spacer(1, 0.2*inch))

    def generate_introduction(self):
        """Generar sección de introducción"""
        self.add_section_title("1. INTRODUCCIÓN AL SISTEMA")

        self.add_text(
            "<b>Sistema de Gestión de Cabañas Rupert</b> es una aplicación web desarrollada "
            "con Django 5.2.8 que permite la gestión integral de reservas de cabañas. "
            "El sistema está diseñado para facilitar la interacción entre clientes y colaboradores "
            "(administradores y empleados) del complejo de cabañas."
        )

        self.add_subsection_title("Características Principales:")
        self.add_text(
            "• <b>Gestión de Usuarios:</b> Sistema dual de autenticación para clientes y colaboradores<br/>"
            "• <b>Reservas en Línea:</b> Los clientes pueden buscar disponibilidad y realizar reservas<br/>"
            "• <b>Procesamiento de Pagos:</b> Soporte para múltiples métodos de pago (efectivo, tarjetas, transferencia, cheque)<br/>"
            "• <b>Gestión de Cabañas:</b> 8 cabañas con diferentes capacidades (2-8 personas)<br/>"
            "• <b>Panel Administrativo:</b> Gestión completa para colaboradores<br/>"
            "• <b>Generación de Boletas:</b> Emisión automática de comprobantes de pago<br/>"
            "• <b>Validaciones Chilenas:</b> Validación de RUT y teléfonos chilenos"
        )

        self.add_subsection_title("Tecnologías Utilizadas:")
        self.add_text(
            "• <b>Backend:</b> Django 5.2.8 (Python)<br/>"
            "• <b>Base de Datos:</b> SQLite (con soporte para MySQL)<br/>"
            "• <b>Frontend:</b> Bootstrap 5.1.3, Font Awesome 6.0<br/>"
            "• <b>Validaciones:</b> JavaScript + Django Forms"
        )

        self.story.append(PageBreak())

    def generate_architecture(self):
        """Generar sección de arquitectura"""
        self.add_section_title("2. ARQUITECTURA DEL PROYECTO")

        self.add_text(
            "El proyecto sigue el patrón de diseño <b>MTV (Model-Template-View)</b> de Django, "
            "que es una variación del patrón MVC (Model-View-Controller)."
        )

        self.add_subsection_title("Estructura de Directorios:")

        structure = """
mi_proyecto/
├── manage.py                    # Utilidad de línea de comandos de Django
├── mi_proyecto/                 # Configuración del proyecto
│   ├── __init__.py
│   ├── settings.py             # Configuraciones globales
│   ├── urls.py                 # URLs principales del proyecto
│   ├── wsgi.py                 # Interfaz WSGI para despliegue
│   └── asgi.py                 # Interfaz ASGI para WebSockets
└── cabanas/                     # Aplicación principal
    ├── __init__.py
    ├── models.py               # Modelos de base de datos
    ├── views.py                # Controladores/Vistas
    ├── urls.py                 # Rutas de la aplicación
    ├── admin.py                # Panel de administración
    ├── utils_optimized.py      # Utilidades y gestores
    ├── config.py               # Configuraciones de la app
    ├── tests.py                # Pruebas unitarias
    ├── templates/cabanas/      # Plantillas HTML
    └── management/
        └── commands/
            └── populate_db.py  # Comando para poblar BD
"""

        self.add_code_block(structure, max_lines=None)

        self.add_subsection_title("Componentes Principales:")

        self.add_text(
            "<b>1. Models (Modelos):</b> Definen la estructura de datos y la lógica de negocio. "
            "Incluyen: Client, Collaborator, Cabin, Reservation, Payment, Receipt."
        )

        self.add_text(
            "<b>2. Views (Vistas):</b> Manejan la lógica de presentación y procesan las solicitudes HTTP. "
            "Incluyen vistas para registro, login, reservas, pagos, y paneles de administración."
        )

        self.add_text(
            "<b>3. Templates (Plantillas):</b> Archivos HTML que definen la presentación visual. "
            "Usan Bootstrap para un diseño responsivo."
        )

        self.add_text(
            "<b>4. Utils (Utilidades):</b> Clases gestoras que encapsulan la lógica de negocio: "
            "CabinManager, ReservationManager, PaymentManager, AuthenticationManager."
        )

        self.story.append(PageBreak())

    def generate_models_section(self):
        """Generar sección de modelos"""
        self.add_section_title("3. MODELOS DE DATOS (models.py)")

        self.add_text(
            "Los modelos definen la estructura de la base de datos. El sistema utiliza 6 modelos principales "
            "que representan las entidades del negocio."
        )

        # Validadores
        self.add_subsection_title("3.1. Validadores Personalizados")

        self.add_text(
            "El sistema incluye validadores personalizados para datos chilenos:"
        )

        validator_code = """def validate_rut(rut):
    \"\"\"Valida formato y dígito verificador del RUT chileno\"\"\"
    rut = rut.replace(".", "").replace("-", "").upper()
    if len(rut) < 8 or len(rut) > 9:
        raise ValidationError("RUT debe tener entre 8 y 9 caracteres")

    rut_num = rut[:-1]
    dv = rut[-1]

    # Calcular dígito verificador
    sum_val = 0
    multiplier = 2
    for digit in reversed(rut_num):
        sum_val += int(digit) * multiplier
        multiplier = 2 if multiplier == 7 else multiplier + 1

    remainder = sum_val % 11
    calculated_dv = str(11 - remainder) if remainder < 2 else 'K' if remainder == 2 else str(11 - remainder)

    if dv != calculated_dv:
        raise ValidationError("Dígito verificador del RUT es incorrecto")"""

        self.add_code_block(validator_code)

        self.add_text(
            "<b>Explicación:</b> Esta función valida el RUT chileno. Primero limpia el formato eliminando "
            "puntos y guiones, luego verifica la longitud. Después calcula el dígito verificador usando el "
            "algoritmo módulo 11 y lo compara con el dígito proporcionado."
        )

        phone_validator = """def validate_chilean_phone(phone):
    \"\"\"Valida formato de teléfono chileno\"\"\"
    phone = phone.replace(" ", "").replace("-", "").replace("+", "")
    if not (len(phone) == 9 and phone.startswith('9') or len(phone) == 11 and phone.startswith('569')):
        raise ValidationError("Teléfono debe tener formato 9XXXXXXXX o 569XXXXXXXX")"""

        self.add_code_block(phone_validator)

        self.add_text(
            "<b>Explicación:</b> Valida que el teléfono sea chileno, aceptando formato nacional "
            "(9 dígitos comenzando con 9) o internacional (11 dígitos comenzando con 569)."
        )

        self.story.append(PageBreak())

        # Modelo Client
        self.add_subsection_title("3.2. Modelo Client (Cliente)")

        client_model = """class Client(models.Model):
    \"\"\"Modelo para clientes\"\"\"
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

    @property
    def full_name(self):
        return f"{self.name} {self.last_name_p} {self.last_name_m}\""""

        self.add_code_block(client_model)

        self.add_text(
            "<b>Explicación:</b> El modelo Client almacena la información de los clientes que reservan cabañas. "
            "Incluye validadores personalizados para RUT y teléfono chileno. Los campos 'rut', 'email' y 'username' "
            "son únicos para evitar duplicados. La propiedad 'full_name' concatena los tres nombres para facilitar "
            "su uso en las vistas."
        )

        self.story.append(PageBreak())

        # Modelo Collaborator
        self.add_subsection_title("3.3. Modelo Collaborator (Colaborador)")

        collab_model = """class Collaborator(models.Model):
    \"\"\"Modelo para colaboradores\"\"\"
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
    updated_at = models.DateTimeField('Actualizado', auto_now=True)"""

        self.add_code_block(collab_model)

        self.add_text(
            "<b>Explicación:</b> Similar al modelo Client, pero con un campo adicional 'role' que diferencia "
            "entre administradores y empleados. Esto permite implementar diferentes niveles de acceso en el sistema."
        )

        self.story.append(PageBreak())

        # Modelo Cabin
        self.add_subsection_title("3.4. Modelo Cabin (Cabaña)")

        cabin_model = """class Cabin(models.Model):
    \"\"\"Modelo para cabañas\"\"\"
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

    @property
    def is_available(self):
        return self.status == 'DISPONIBLE'

    def check_availability(self, check_in_date, check_out_date):
        \"\"\"Verifica disponibilidad en fechas específicas\"\"\"
        from django.db.models import Q
        conflicting_reservations = self.reservation_set.filter(
            Q(status__in=['PENDIENTE', 'CONFIRMADA']) &
            ~(Q(check_out_date__lte=check_in_date) | Q(check_in_date__gte=check_out_date))
        )
        return not conflicting_reservations.exists()"""

        self.add_code_block(cabin_model)

        self.add_text(
            "<b>Explicación:</b> Representa las cabañas del complejo. El método 'check_availability' es crucial: "
            "verifica si hay reservas que se solapen con las fechas solicitadas. Usa una consulta compleja con Q objects "
            "para buscar conflictos: una reserva NO conflictúa si termina antes del check-in solicitado o comienza "
            "después del check-out solicitado. La negación de esto (~) encuentra los conflictos."
        )

        self.story.append(PageBreak())

        # Modelo Reservation
        self.add_subsection_title("3.5. Modelo Reservation (Reserva)")

        reservation_model = """class Reservation(models.Model):
    \"\"\"Modelo para reservas\"\"\"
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

    def save(self, *args, **kwargs):
        # Calcular automáticamente noches, subtotal, impuesto y total
        if self.check_in_date and self.check_out_date:
            self.nights = (self.check_out_date - self.check_in_date).days
            self.subtotal = self.price_per_night * self.nights
            self.tax = self.subtotal * Decimal('0.19')  # IVA 19%
            self.total = self.subtotal + self.tax
        super().save(*args, **kwargs)"""

        self.add_code_block(reservation_model)

        self.add_text(
            "<b>Explicación:</b> Modelo central del sistema que conecta clientes con cabañas. El método 'save' "
            "sobrescrito realiza cálculos automáticos: calcula las noches entre fechas, el subtotal multiplicando "
            "precio por noches, el IVA (19% en Chile) y el total. Esto asegura que los cálculos sean consistentes "
            "y se actualicen automáticamente si cambian las fechas."
        )

        self.story.append(PageBreak())

        # Modelos Payment y Receipt
        self.add_subsection_title("3.6. Modelos Payment y Receipt (Pago y Boleta)")

        payment_receipt = """class Payment(models.Model):
    \"\"\"Modelo para pagos\"\"\"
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

class Receipt(models.Model):
    \"\"\"Modelo para boletas\"\"\"
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, verbose_name='Reserva')
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, verbose_name='Pago')
    business_name = models.CharField('Razón Social', max_length=200, default='Cabañas Rupert Ltda.')
    issue_date = models.DateTimeField('Fecha de Emisión', auto_now_add=True)
    # ... más campos de la boleta"""

        self.add_code_block(payment_receipt)

        self.add_text(
            "<b>Explicación:</b> Payment registra los pagos realizados con múltiples métodos. Receipt genera "
            "comprobantes de pago con todos los datos necesarios para cumplir con requisitos fiscales. "
            "La relación es: una Reserva puede tener múltiples Pagos, y cada Pago genera un Receipt."
        )

        self.story.append(PageBreak())

    def generate_views_section(self):
        """Generar sección de vistas"""
        self.add_section_title("4. VISTAS Y CONTROLADORES (views.py)")

        self.add_text(
            "Las vistas manejan la lógica de la aplicación, procesando solicitudes HTTP y retornando respuestas. "
            "El sistema incluye vistas para autenticación, reservas, pagos y administración."
        )

        # Home y Login
        self.add_subsection_title("4.1. Vista Principal y Autenticación")

        home_login = """def home(request):
    \"\"\"Página principal del sistema\"\"\"
    return render(request, 'cabanas/home.html')

def client_login(request):
    \"\"\"Login de clientes\"\"\"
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

    return render(request, 'cabanas/client_login.html')"""

        self.add_code_block(home_login)

        self.add_text(
            "<b>Explicación:</b> La vista de login utiliza el AuthenticationManager para validar credenciales. "
            "Si son correctas, guarda el ID del cliente en la sesión (Django sessions) y redirige al dashboard. "
            "El sistema usa sesiones en lugar del sistema de autenticación integrado de Django para mayor flexibilidad."
        )

        self.story.append(PageBreak())

        # Registro
        self.add_subsection_title("4.2. Registro de Clientes")

        register_code = """def client_register(request):
    \"\"\"Registro de nuevos clientes con validación mejorada\"\"\"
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

    return render(request, 'cabanas/client_register.html')"""

        self.add_code_block(register_code)

        self.add_text(
            "<b>Explicación:</b> El registro incluye múltiples validaciones: contraseñas coincidentes, "
            "aceptación de términos, y validaciones de datos (RUT, email, teléfono) delegadas al AuthenticationManager. "
            "Si hay errores, devuelve el formulario con los datos ingresados para que el usuario no tenga que volver a escribirlos."
        )

        self.story.append(PageBreak())

        # Verificar disponibilidad
        self.add_subsection_title("4.3. Verificación de Disponibilidad")

        availability_code = """def check_availability(request):
    \"\"\"Verificar disponibilidad de cabañas\"\"\"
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

    return render(request, 'cabanas/check_availability.html')"""

        self.add_code_block(availability_code)

        self.add_text(
            "<b>Explicación:</b> Esta vista es crítica para el negocio. Valida que las fechas sean futuras "
            "y lógicas (salida después de entrada), luego usa CabinManager para buscar cabañas disponibles. "
            "El sistema calcula automáticamente las noches y pasa toda la información al template de resultados."
        )

        self.story.append(PageBreak())

        # Crear reserva y procesar pago
        self.add_subsection_title("4.4. Creación de Reservas y Procesamiento de Pagos")

        reservation_payment = """def make_reservation(request):
    \"\"\"Crear nueva reserva\"\"\"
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
    \"\"\"Procesar pago de reserva\"\"\"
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
    return render(request, 'cabanas/reservation_payment.html', context)"""

        self.add_code_block(reservation_payment)

        self.add_text(
            "<b>Explicación:</b> El flujo de reserva está dividido en dos pasos: primero se crea la reserva "
            "usando ReservationManager, que valida disponibilidad y calcula precios. Si tiene éxito, redirige "
            "al pago. La vista de pago verifica que el cliente sea dueño de la reserva (seguridad) antes de "
            "procesar el pago y generar la boleta."
        )

        self.story.append(PageBreak())

        # Dashboards
        self.add_subsection_title("4.5. Paneles de Control (Dashboards)")

        dashboards = """def client_dashboard(request):
    \"\"\"Panel principal de cliente\"\"\"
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
    \"\"\"Panel principal de colaborador\"\"\"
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
    return render(request, 'cabanas/collaborator_dashboard.html', context)"""

        self.add_code_block(dashboards)

        self.add_text(
            "<b>Explicación:</b> Los dashboards verifican la autenticación comprobando la sesión. "
            "El dashboard de clientes muestra sus últimas 5 reservas. El dashboard de colaboradores "
            "muestra estadísticas clave del negocio: total de reservas, pendientes, y cabañas disponibles. "
            "Esto permite a los administradores tener una vista rápida del estado del negocio."
        )

        self.story.append(PageBreak())

    def generate_urls_section(self):
        """Generar sección de URLs"""
        self.add_section_title("5. RUTAS Y URLs (urls.py)")

        self.add_text(
            "El archivo urls.py define las rutas de la aplicación, mapeando URLs a sus vistas correspondientes. "
            "Django usa un sistema de enrutamiento basado en patrones."
        )

        urls_code = """from django.urls import path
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
]"""

        self.add_code_block(urls_code)

        self.add_text(
            "<b>Explicación:</b> Las rutas están organizadas por funcionalidad:<br/>"
            "• <b>Autenticación:</b> Login separado para clientes y colaboradores, registro y logout<br/>"
            "• <b>Clientes:</b> Dashboard, perfil y lista de reservas<br/>"
            "• <b>Colaboradores:</b> Dashboard administrativo, gestión de cabañas, reservas y reportes<br/>"
            "• <b>Reservas:</b> Listado de cabañas, verificación de disponibilidad, creación y pago<br/>"
            "• <b>API:</b> Endpoint AJAX para verificación dinámica de disponibilidad<br/><br/>"
            "Nota: Los parámetros en la URL como &lt;int:reservation_id&gt; son capturados y pasados "
            "automáticamente como argumentos a las vistas."
        )

        self.story.append(PageBreak())

    def generate_utils_section(self):
        """Generar sección de utilidades"""
        self.add_section_title("6. UTILIDADES OPTIMIZADAS (utils_optimized.py)")

        self.add_text(
            "Este archivo contiene clases gestoras que encapsulan la lógica de negocio. Separa la lógica "
            "compleja de las vistas, siguiendo el principio de responsabilidad única (SRP) de SOLID."
        )

        # CabinManager
        self.add_subsection_title("6.1. CabinManager")

        cabin_manager = """class CabinManager:
    \"\"\"Gestor optimizado de cabañas\"\"\"

    @staticmethod
    def get_available_cabins(start_date, end_date, guests):
        \"\"\"Obtener cabañas disponibles\"\"\"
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
        \"\"\"Cambiar estado de cabaña\"\"\"
        try:
            cabin = Cabin.objects.get(id=cabin_id)
            old_status = cabin.status
            cabin.status = new_status
            cabin.save()
            logger.info(f"Cabaña {cabin_id} cambió de {old_status} a {new_status}")
            return f"Cabaña {cabin_id} cambió de {old_status} a {new_status}"
        except Cabin.DoesNotExist:
            return "Cabaña no encontrada\""""

        self.add_code_block(cabin_manager)

        self.add_text(
            "<b>Explicación:</b> CabinManager gestiona operaciones con cabañas. El método 'get_available_cabins' "
            "primero filtra por capacidad y estado DISPONIBLE (optimización: evita verificar cabañas que no pueden "
            "alojar al grupo o están en mantenimiento), luego verifica la disponibilidad en fechas específicas. "
            "El método 'change_cabin_status' incluye logging para auditoría."
        )

        self.story.append(PageBreak())

        # ReservationManager
        self.add_subsection_title("6.2. ReservationManager")

        reservation_manager = """class ReservationManager:
    \"\"\"Gestor optimizado de reservas\"\"\"

    @staticmethod
    def create_reservation(client_id, cabin_id, start_date, end_date, guests, collaborator_id=None):
        \"\"\"Crear nueva reserva\"\"\"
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
            return {"success": False, "message": "Error al crear reserva"}"""

        self.add_code_block(reservation_manager)

        self.add_text(
            "<b>Explicación:</b> Este gestor centraliza la lógica de creación de reservas. Realiza múltiples "
            "validaciones: verifica que la cabaña esté disponible, que las fechas sean válidas (al menos 1 noche), "
            "y captura cualquier error durante la creación. Retorna un diccionario con 'success' y datos/mensaje, "
            "un patrón consistente que facilita el manejo de respuestas en las vistas."
        )

        self.story.append(PageBreak())

        # PaymentManager
        self.add_subsection_title("6.3. PaymentManager")

        payment_manager = """class PaymentManager:
    \"\"\"Gestor optimizado de pagos\"\"\"

    PAYMENT_METHODS = {
        1: "EFECTIVO", 2: "TARJETA_DEBITO", 3: "TARJETA_CREDITO",
        4: "TRANSFERENCIA", 5: "CHEQUE"
    }

    @staticmethod
    def process_payment(reservation_id, payment_method, transaction_reference=None):
        \"\"\"Procesar pago\"\"\"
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
        \"\"\"Generar boleta\"\"\"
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
        )"""

        self.add_code_block(payment_manager)

        self.add_text(
            "<b>Explicación:</b> PaymentManager maneja el procesamiento de pagos y generación de boletas. "
            "Usa un diccionario para mapear IDs de métodos de pago a nombres (facilita el uso en formularios HTML). "
            "Cuando procesa un pago exitoso, automáticamente cambia el estado de la reserva a CONFIRMADA y genera "
            "la boleta. El método 'generate_receipt' copia todos los datos de la reserva al receipt para mantener "
            "un registro inmutable (importante para auditoría fiscal)."
        )

        self.story.append(PageBreak())

        # AuthenticationManager
        self.add_subsection_title("6.4. AuthenticationManager")

        auth_manager = """class AuthenticationManager:
    \"\"\"Gestor optimizado de autenticación\"\"\"

    @staticmethod
    def validate_client_credentials(username, password):
        \"\"\"Validar credenciales de cliente\"\"\"
        try:
            client = Client.objects.get(username__iexact=username, password=password, active=True)
            return True, client
        except Client.DoesNotExist:
            return False, None

    @staticmethod
    def register_client(data):
        \"\"\"Registrar nuevo cliente con validaciones\"\"\"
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
            return {"success": False, "message": "Error al registrar cliente"}"""

        self.add_code_block(auth_manager)

        self.add_text(
            "<b>Explicación:</b> AuthenticationManager centraliza la autenticación y registro. "
            "La validación de credenciales usa '__iexact' para búsqueda case-insensitive (permite 'Admin', 'admin', 'ADMIN'). "
            "El registro realiza validaciones en cascada: primero formato, luego duplicados, finalmente creación. "
            "Esto asegura que los mensajes de error sean específicos y útiles para el usuario. "
            "Nota: En producción, las contraseñas deberían hashearse (bcrypt, Argon2), no guardarse en texto plano."
        )

        self.story.append(PageBreak())

    def generate_config_section(self):
        """Generar sección de configuración"""
        self.add_section_title("7. CONFIGURACIÓN (config.py y settings.py)")

        # Config.py
        self.add_subsection_title("7.1. Configuración de la Aplicación (config.py)")

        self.add_text(
            "Este archivo centraliza las configuraciones específicas de la aplicación, separándolas "
            "de las configuraciones de Django."
        )

        config_code = """DEMO_CREDENTIALS = {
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

CABIN_CONFIG = {
    'total_cabins': 8,
    'default_tax_rate': 0.19,  # 19% IVA
    'min_stay_days': 1,
    'max_stay_days': 30,
    'check_in_time': '15:00',
    'check_out_time': '11:00'
}

SYSTEM_MESSAGES = {
    'login_success': 'Bienvenido al sistema',
    'login_failed': 'Credenciales incorrectas',
    'registration_success': 'Cuenta creada exitosamente',
    'reservation_success': 'Reserva creada exitosamente',
    'payment_success': 'Pago procesado exitosamente'
}"""

        self.add_code_block(config_code)

        self.add_text(
            "<b>Explicación:</b> Separar la configuración en un archivo dedicado facilita el mantenimiento. "
            "DEMO_CREDENTIALS almacena credenciales de prueba. CABIN_CONFIG centraliza reglas de negocio "
            "(tasa de IVA, estancias mínimas/máximas, horarios). SYSTEM_MESSAGES permite modificar mensajes "
            "sin tocar el código de las vistas. Esto sigue el principio 'Don't Repeat Yourself' (DRY)."
        )

        self.story.append(PageBreak())

        # Settings.py
        self.add_subsection_title("7.2. Configuración de Django (settings.py)")

        settings_code = """# Configuración de base de datos
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Configuración alternativa para MySQL (comentada)
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'rupert',
#         'USER': 'root',
#         'PASSWORD': 'Atomico_2001',
#         'HOST': '127.0.0.1',
#         'PORT': '3306',
#     }
# }

# Internacionalización
LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True

# Aplicaciones instaladas
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'cabanas',  # Nuestra aplicación
]"""

        self.add_code_block(settings_code)

        self.add_text(
            "<b>Explicación:</b> Django settings.py es el corazón de la configuración del proyecto. "
            "Puntos clave:<br/>"
            "• <b>Base de Datos:</b> Por defecto usa SQLite (archivo local), ideal para desarrollo. "
            "Incluye configuración comentada para MySQL en producción.<br/>"
            "• <b>Internacionalización:</b> LANGUAGE_CODE='es-cl' y TIME_ZONE='America/Santiago' "
            "configuran el sistema para Chile, afectando formatos de fecha, hora y mensajes.<br/>"
            "• <b>INSTALLED_APPS:</b> Lista las aplicaciones activas. Incluye apps de Django "
            "(admin, auth, sessions) y nuestra app 'cabanas'.<br/>"
            "• <b>Seguridad:</b> DEBUG=True solo para desarrollo. En producción debe ser False."
        )

        self.story.append(PageBreak())

    def generate_admin_section(self):
        """Generar sección de admin"""
        self.add_section_title("8. PANEL DE ADMINISTRACIÓN (admin.py)")

        self.add_text(
            "Django incluye un panel de administración automático. El archivo admin.py lo personaliza "
            "para cada modelo, definiendo cómo se visualizan y editan los datos."
        )

        admin_code = """@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'rut', 'email', 'phone', 'username', 'active', 'created_at']
    list_filter = ['active', 'created_at']
    search_fields = ['name', 'last_name_p', 'last_name_m', 'rut', 'email', 'username']
    list_editable = ['active']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['id', 'client', 'cabin', 'check_in_date', 'check_out_date',
                   'guests', 'total', 'status', 'created_at']
    list_filter = ['status', 'check_in_date', 'created_at', 'cabin']
    search_fields = ['client__name', 'client__last_name_p', 'client__rut']
    date_hierarchy = 'check_in_date'
    readonly_fields = ['nights', 'subtotal', 'tax', 'total', 'created_at', 'updated_at']

    fieldsets = (
        ('Información Básica', {
            'fields': ('client', 'cabin', 'collaborator', 'status')
        }),
        ('Fechas y Huéspedes', {
            'fields': ('check_in_date', 'check_out_date', 'guests', 'nights')
        }),
        ('Precios', {
            'fields': ('price_per_night', 'subtotal', 'tax', 'total')
        }),
        ('Metadatos', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )"""

        self.add_code_block(admin_code)

        self.add_text(
            "<b>Explicación:</b> Las clases Admin personalizan el panel de administración:<br/>"
            "• <b>list_display:</b> Columnas mostradas en la lista<br/>"
            "• <b>list_filter:</b> Filtros laterales para búsqueda rápida<br/>"
            "• <b>search_fields:</b> Campos incluidos en la búsqueda de texto<br/>"
            "• <b>list_editable:</b> Campos editables directamente desde la lista<br/>"
            "• <b>readonly_fields:</b> Campos de solo lectura (calculados automáticamente)<br/>"
            "• <b>date_hierarchy:</b> Navegación por fechas en la parte superior<br/>"
            "• <b>fieldsets:</b> Organiza campos en secciones en el formulario de edición<br/><br/>"
            "La notación 'client__name' permite buscar por campos de modelos relacionados (búsqueda por nombre del cliente en reservas)."
        )

        self.story.append(PageBreak())

    def generate_populate_section(self):
        """Generar sección de populate_db"""
        self.add_section_title("9. POBLACIÓN DE DATOS (populate_db.py)")

        self.add_text(
            "Django permite crear comandos personalizados. Este comando puebla la base de datos con datos de prueba, "
            "facilitando el desarrollo y testing."
        )

        populate_code = """class Command(BaseCommand):
    help = 'Poblar la base de datos con datos de prueba'

    def handle(self, *args, **options):
        self.stdout.write("Creando cabanas...")

        # Crear cabanas
        cabins_data = [
            {
                'capacity': 2,
                'price_per_night': Decimal('45000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana romantica para 2 personas',
                'amenities': 'Chimenea, Jacuzzi, WiFi'
            },
            {
                'capacity': 4,
                'price_per_night': Decimal('75000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana familiar para 4 personas',
                'amenities': 'Cocina completa, WiFi, TV'
            },
            # ... más cabañas
        ]

        for i, cabin_data in enumerate(cabins_data, 1):
            cabin, created = Cabin.objects.get_or_create(
                id=i,
                defaults=cabin_data
            )
            if created:
                self.stdout.write(f"Cabana {cabin.id} creada")
            else:
                self.stdout.write(f"Cabana {cabin.id} ya existe")"""

        self.add_code_block(populate_code)

        self.add_text(
            "<b>Explicación:</b> Los comandos personalizados de Django heredan de BaseCommand. "
            "El método 'handle' contiene la lógica del comando. Usa 'get_or_create' que:"
        )

        self.add_text(
            "1. Busca un objeto con los criterios dados (id=i)<br/>"
            "2. Si existe, lo retorna con created=False<br/>"
            "3. Si no existe, lo crea con los valores de 'defaults' y retorna created=True<br/><br/>"
            "Esto hace el comando idempotente (puede ejecutarse múltiples veces sin duplicar datos). "
            "El comando se ejecuta con: <b>python manage.py populate_db</b>"
        )

        self.story.append(PageBreak())

    def generate_conclusions(self):
        """Generar conclusiones"""
        self.add_section_title("10. CONCLUSIONES")

        self.add_text(
            "<b>Resumen del Sistema:</b> El Sistema de Gestión de Cabañas Rupert es una aplicación web completa "
            "que demuestra las capacidades de Django para desarrollo rápido de aplicaciones empresariales."
        )

        self.add_subsection_title("Fortalezas del Sistema:")

        self.add_text(
            "✓ <b>Arquitectura Limpia:</b> Separación clara de responsabilidades con el patrón MTV<br/>"
            "✓ <b>Validaciones Robustas:</b> Validación de RUT, email y teléfonos chilenos<br/>"
            "✓ <b>Gestión de Sesiones:</b> Sistema de autenticación dual para clientes y colaboradores<br/>"
            "✓ <b>Cálculos Automáticos:</b> IVA, totales y noches calculados automáticamente<br/>"
            "✓ <b>Código Reutilizable:</b> Gestores (Managers) encapsulan lógica de negocio<br/>"
            "✓ <b>Panel Administrativo:</b> Interfaz de administración completa y personalizada<br/>"
            "✓ <b>Manejo de Errores:</b> Mensajes de error claros y específicos para el usuario"
        )

        self.add_subsection_title("Mejoras Recomendadas para Producción:")

        self.add_text(
            "⚠ <b>Seguridad de Contraseñas:</b> Implementar hashing (bcrypt/Argon2) en lugar de texto plano<br/>"
            "⚠ <b>Autenticación:</b> Usar el sistema de autenticación integrado de Django<br/>"
            "⚠ <b>Validación CSRF:</b> Habilitar protección CSRF en todas las vistas POST<br/>"
            "⚠ <b>Paginación:</b> Implementar paginación en listas largas<br/>"
            "⚠ <b>Caché:</b> Implementar caché para consultas frecuentes<br/>"
            "⚠ <b>Pruebas:</b> Desarrollar suite completa de tests unitarios e integración<br/>"
            "⚠ <b>API REST:</b> Considerar Django REST Framework para API más robusta<br/>"
            "⚠ <b>Logs:</b> Implementar logging más detallado para auditoría y debugging<br/>"
            "⚠ <b>Archivos Estáticos:</b> Configurar CDN para archivos estáticos en producción<br/>"
            "⚠ <b>Base de Datos:</b> Migrar a PostgreSQL o MySQL en producción"
        )

        self.add_subsection_title("Tecnologías y Patrones Aplicados:")

        self.add_text(
            "• <b>MTV (Model-Template-View):</b> Patrón arquitectónico de Django<br/>"
            "• <b>ORM (Object-Relational Mapping):</b> Abstracción de base de datos<br/>"
            "• <b>DRY (Don't Repeat Yourself):</b> Reutilización de código<br/>"
            "• <b>SRP (Single Responsibility Principle):</b> Gestores especializados<br/>"
            "• <b>SOLID Principles:</b> Diseño orientado a objetos<br/>"
            "• <b>Dependency Injection:</b> Inyección de dependencias en gestores<br/>"
            "• <b>Factory Pattern:</b> Creación de objetos en gestores"
        )

        self.add_text(
            "<b>Conclusión Final:</b> Este sistema demuestra un desarrollo profesional con Django, "
            "implementando funcionalidades completas de gestión de reservas. La arquitectura es escalable "
            "y mantenible, siguiendo las mejores prácticas de desarrollo web. Con las mejoras de seguridad "
            "recomendadas, el sistema estaría listo para ambiente de producción."
        )

        self.story.append(Spacer(1, 0.5*inch))

        end_note = Paragraph(
            "<i>--- Fin del Reporte Técnico ---</i>",
            self.styles['CustomBody']
        )
        self.story.append(end_note)

    def build(self):
        """Construir el PDF"""
        print("Generando portada...")
        self.add_cover_page()

        print("Generando índice...")
        self.add_index()

        print("Generando introducción...")
        self.generate_introduction()

        print("Generando sección de arquitectura...")
        self.generate_architecture()

        print("Generando sección de modelos...")
        self.generate_models_section()

        print("Generando sección de vistas...")
        self.generate_views_section()

        print("Generando sección de URLs...")
        self.generate_urls_section()

        print("Generando sección de utilidades...")
        self.generate_utils_section()

        print("Generando sección de configuración...")
        self.generate_config_section()

        print("Generando sección de administración...")
        self.generate_admin_section()

        print("Generando sección de población de datos...")
        self.generate_populate_section()

        print("Generando conclusiones...")
        self.generate_conclusions()

        print(f"Construyendo PDF: {self.output_filename}")
        self.doc.build(self.story)
        print(f"✓ PDF generado exitosamente: {self.output_filename}")


if __name__ == "__main__":
    generator = CodeReportGenerator("/home/user/cabannas/Reporte_Sistema_Cabanas.pdf")
    generator.build()
