# 🏔️ Sistema de Gestión de Cabañas Rupert - Django

Sistema web moderno para gestión de reservas de cabañas, desarrollado con Django y Bootstrap.

## 🚀 Inicio Rápido

### 1. Iniciar el Servidor
```bash
cd mi_proyecto
python manage.py runserver
```

### 2. Acceder al Sistema
- **Web Principal**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 👥 Credenciales de Prueba

### 🧑‍💼 Admin Django
- Usuario: `admin`
- Contraseña: `admin123`

### 👤 Clientes
- Usuario: `pmartinez` | Contraseña: `cliente123`
- Usuario: `afernandez` | Contraseña: `cliente456`

### 👨‍💼 Colaboradores
- Usuario: `jgonzalez` | Contraseña: `admin123` (Admin)
- Usuario: `mrodriguez` | Contraseña: `emp123` (Empleado)

## 📋 Características Principales

### Para Clientes
- ✅ Registro de usuario con validación completa
- ✅ Login y autenticación
- ✅ Búsqueda de cabañas disponibles
- ✅ Sistema de reservas
- ✅ Procesamiento de pagos
- ✅ Panel personal

### Para Colaboradores
- ✅ Gestión de cabañas
- ✅ Administración de reservas
- ✅ Reportes del sistema
- ✅ Panel administrativo

## 🏗️ Estructura del Proyecto

```
mi_proyecto/
├── manage.py                          # Comando principal de Django
├── mi_proyecto/                       # Configuración del proyecto
│   ├── settings.py                    # Configuraciones
│   └── urls.py                        # URLs principales
└── cabanas/                           # Aplicación principal
    ├── models.py                      # Modelos de BD
    ├── views.py                       # Lógica de vistas
    ├── urls.py                        # URLs de la app
    ├── utils_optimized.py             # Utilidades optimizadas
    ├── config.py                      # Configuraciones
    ├── admin.py                       # Admin de Django
    ├── templates/cabanas/             # Templates HTML
    └── management/commands/           # Comandos personalizados
        └── populate_db.py             # Poblar BD con datos de prueba
```

## 🎯 Funcionalidades Destacadas

### 📝 Registro de Usuario Mejorado
- ✅ Validación de RUT chileno en tiempo real
- ✅ Verificación de contraseñas coincidentes
- ✅ Validación de campos obligatorios
- ✅ Términos y condiciones
- ✅ Interfaz intuitiva con Bootstrap

### 🏠 Gestión de Cabañas
- ✅ 8 cabañas preconfiguradas
- ✅ Capacidades: 2-8 personas
- ✅ Estados: Disponible, Ocupada, Mantenimiento, Limpieza
- ✅ Precios desde $45,000 a $120,000 por noche

### 💳 Sistema de Pagos
- ✅ Múltiples métodos: Efectivo, Tarjetas, Transferencia, Cheque
- ✅ Cálculo automático de IVA (19%)
- ✅ Generación de boletas
- ✅ Confirmaciones de pago

## 🔧 Comandos Útiles

### Resetear Base de Datos
```bash
python manage.py flush
python manage.py populate_db
```

### Crear Superusuario
```bash
python manage.py createsuperuser
```

### Ver Logs del Sistema
Los logs se guardan automáticamente en la consola de Django.

## 📱 Tecnologías Utilizadas

- **Backend**: Django 5.2.8
- **Frontend**: Bootstrap 5.1.3, Font Awesome 6.0
- **Base de Datos**: SQLite (con soporte para MySQL)
- **Validaciones**: JavaScript + Django Forms
- **Estilos**: CSS personalizado

## 🌟 Páginas Principales

1. **Inicio** (`/`) - Página principal con información
2. **Registro** (`/register/`) - Formulario de registro optimizado
3. **Login Cliente** (`/login/client/`) - Acceso de clientes
4. **Login Colaborador** (`/login/collaborator/`) - Acceso de staff
5. **Disponibilidad** (`/availability/`) - Búsqueda de cabañas
6. **Dashboard Cliente** - Panel personal del cliente
7. **Dashboard Colaborador** - Panel administrativo

## 🛠️ Personalización

### Cambiar Configuraciones
Edita `cabanas/config.py` para modificar:
- Credenciales por defecto
- Configuración de cabañas
- Mensajes del sistema

### Agregar Nuevas Cabañas
```python
python manage.py shell
# Crear nueva cabaña en la BD
```

## 📞 Soporte

Para dudas o problemas:
1. Revisa los logs en la consola de Django
2. Verifica las credenciales de prueba
3. Asegúrate de que el servidor esté ejecutándose

---

**Desarrollado con ❤️ para Cabañas Rupert**