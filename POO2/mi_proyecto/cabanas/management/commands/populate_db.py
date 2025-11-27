from django.core.management.base import BaseCommand
from cabanas.models import Client, Collaborator, Cabin, Reservation
from decimal import Decimal
from datetime import date, timedelta


class Command(BaseCommand):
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
            {
                'capacity': 6,
                'price_per_night': Decimal('95000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana grande para 6 personas',
                'amenities': 'Cocina, Parrilla, WiFi, TV'
            },
            {
                'capacity': 2,
                'price_per_night': Decimal('50000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana de lujo para 2 personas',
                'amenities': 'Jacuzzi privado, Minibar, WiFi'
            },
            {
                'capacity': 4,
                'price_per_night': Decimal('80000.00'),
                'status': 'MANTENIMIENTO',
                'description': 'Cabana familiar premium',
                'amenities': 'Cocina, Jacuzzi, WiFi, TV'
            },
            {
                'capacity': 8,
                'price_per_night': Decimal('120000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana para grupos grandes',
                'amenities': 'Cocina completa, Parrilla, WiFi'
            },
            {
                'capacity': 3,
                'price_per_night': Decimal('65000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana intermedia',
                'amenities': 'Cocina basica, WiFi'
            },
            {
                'capacity': 5,
                'price_per_night': Decimal('85000.00'),
                'status': 'DISPONIBLE',
                'description': 'Cabana familiar extendida',
                'amenities': 'Cocina, WiFi, TV, Parrilla'
            }
        ]
        
        for i, cabin_data in enumerate(cabins_data, 1):
            cabin, created = Cabin.objects.get_or_create(
                id=i,
                defaults=cabin_data
            )
            if created:
                self.stdout.write(f"Cabana {cabin.id} creada")
            else:
                self.stdout.write(f"Cabana {cabin.id} ya existe")

        self.stdout.write("\nCreando colaboradores...")
        
        # Crear colaboradores
        collaborators_data = [
            {
                'name': 'Juan',
                'last_name_p': 'Gonzalez',
                'last_name_m': 'Perez',
                'rut': '12345678-9',
                'email': 'juan.gonzalez@cabanas.com',
                'phone': '912345678',
                'username': 'jgonzalez',
                'password': 'admin123',
                'role': 'admin'
            },
            {
                'name': 'Maria',
                'last_name_p': 'Rodriguez',
                'last_name_m': 'Silva',
                'rut': '98765432-1',
                'email': 'maria.rodriguez@cabanas.com',
                'phone': '987654321',
                'username': 'mrodriguez',
                'password': 'emp123',
                'role': 'employee'
            }
        ]

        for collab_data in collaborators_data:
            collaborator, created = Collaborator.objects.get_or_create(
                username=collab_data['username'],
                defaults=collab_data
            )
            if created:
                self.stdout.write(f"Colaborador {collaborator.full_name} creado")
            else:
                self.stdout.write(f"Colaborador {collaborator.full_name} ya existe")

        self.stdout.write("\nCreando clientes...")
        
        # Crear clientes
        clients_data = [
            {
                'name': 'Pedro',
                'last_name_p': 'Martinez',
                'last_name_m': 'Garcia',
                'rut': '16789123-4',
                'email': 'pedro.martinez@email.com',
                'phone': '912345679',
                'address': 'Av. Principal 123, Santiago',
                'username': 'pmartinez',
                'password': 'cliente123'
            },
            {
                'name': 'Ana',
                'last_name_p': 'Fernandez',
                'last_name_m': 'Lopez',
                'rut': '15678912-3',
                'email': 'ana.fernandez@email.com',
                'phone': '987654322',
                'address': 'Calle Falsa 456, Valparaiso',
                'username': 'afernandez',
                'password': 'cliente456'
            }
        ]

        for client_data in clients_data:
            client, created = Client.objects.get_or_create(
                username=client_data['username'],
                defaults=client_data
            )
            if created:
                self.stdout.write(f"Cliente {client.full_name} creado")
            else:
                self.stdout.write(f"Cliente {client.full_name} ya existe")

        self.stdout.write("\nDatos de prueba creados exitosamente!")
        self.stdout.write("\nCredenciales de prueba:")
        self.stdout.write("\nCLIENTES:")
        self.stdout.write("  Usuario: pmartinez | Contrasena: cliente123")
        self.stdout.write("  Usuario: afernandez | Contrasena: cliente456")
        self.stdout.write("\nCOLABORADORES:")
        self.stdout.write("  Usuario: jgonzalez | Contrasena: admin123 (Admin)")
        self.stdout.write("  Usuario: mrodriguez | Contrasena: emp123 (Empleado)")