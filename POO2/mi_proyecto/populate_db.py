"""
Script para poblar la base de datos con datos de prueba
"""
from cabanas.models import Client, Collaborator, Cabin, Reservation
from decimal import Decimal
from datetime import date, timedelta


def create_sample_data():
    """Crear datos de prueba"""
    
    print("Creando cabañas...")
    # Crear cabañas
    cabins_data = [
        {
            'id': 1,
            'capacity': 2,
            'price_per_night': Decimal('45000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña romántica para 2 personas',
            'amenities': 'Chimenea, Jacuzzi, WiFi'
        },
        {
            'id': 2,
            'capacity': 4,
            'price_per_night': Decimal('75000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña familiar para 4 personas',
            'amenities': 'Cocina completa, WiFi, TV'
        },
        {
            'id': 3,
            'capacity': 6,
            'price_per_night': Decimal('95000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña grande para 6 personas',
            'amenities': 'Cocina, Parrilla, WiFi, TV'
        },
        {
            'id': 4,
            'capacity': 2,
            'price_per_night': Decimal('50000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña de lujo para 2 personas',
            'amenities': 'Jacuzzi privado, Minibar, WiFi'
        },
        {
            'id': 5,
            'capacity': 4,
            'price_per_night': Decimal('80000.00'),
            'status': 'MANTENIMIENTO',
            'description': 'Cabaña familiar premium',
            'amenities': 'Cocina, Jacuzzi, WiFi, TV'
        },
        {
            'id': 6,
            'capacity': 8,
            'price_per_night': Decimal('120000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña para grupos grandes',
            'amenities': 'Cocina completa, Parrilla, WiFi'
        },
        {
            'id': 7,
            'capacity': 3,
            'price_per_night': Decimal('65000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña intermedia',
            'amenities': 'Cocina básica, WiFi'
        },
        {
            'id': 8,
            'capacity': 5,
            'price_per_night': Decimal('85000.00'),
            'status': 'DISPONIBLE',
            'description': 'Cabaña familiar extendida',
            'amenities': 'Cocina, WiFi, TV, Parrilla'
        }
    ]
    
    for cabin_data in cabins_data:
        cabin, created = Cabin.objects.get_or_create(
            id=cabin_data['id'],
            defaults=cabin_data
        )
        if created:
            print(f"✅ Cabaña {cabin.id} creada")
        else:
            print(f"⚠️ Cabaña {cabin.id} ya existe")

    print("\nCreando colaboradores...")
    # Crear colaboradores
    collaborators_data = [
        {
            'name': 'Juan',
            'last_name_p': 'González',
            'last_name_m': 'Pérez',
            'rut': '12345678-9',
            'email': 'juan.gonzalez@cabanas.com',
            'phone': '912345678',
            'username': 'jgonzalez',
            'password': 'admin123',
            'role': 'admin'
        },
        {
            'name': 'María',
            'last_name_p': 'Rodríguez',
            'last_name_m': 'Silva',
            'rut': '98765432-1',
            'email': 'maria.rodriguez@cabanas.com',
            'phone': '987654321',
            'username': 'mrodriguez',
            'password': 'emp123',
            'role': 'employee'
        },
        {
            'name': 'Carlos',
            'last_name_p': 'López',
            'last_name_m': 'Morales',
            'rut': '11223344-5',
            'email': 'carlos.lopez@cabanas.com',
            'phone': '956789123',
            'username': 'clopez',
            'password': 'emp456',
            'role': 'employee'
        }
    ]

    for collab_data in collaborators_data:
        collaborator, created = Collaborator.objects.get_or_create(
            username=collab_data['username'],
            defaults=collab_data
        )
        if created:
            print(f"✅ Colaborador {collaborator.full_name} creado")
        else:
            print(f"⚠️ Colaborador {collaborator.full_name} ya existe")

    print("\nCreando clientes...")
    # Crear clientes
    clients_data = [
        {
            'name': 'Pedro',
            'last_name_p': 'Martínez',
            'last_name_m': 'García',
            'rut': '16789123-4',
            'email': 'pedro.martinez@email.com',
            'phone': '912345679',
            'address': 'Av. Principal 123, Santiago',
            'username': 'pmartinez',
            'password': 'cliente123'
        },
        {
            'name': 'Ana',
            'last_name_p': 'Fernández',
            'last_name_m': 'López',
            'rut': '15678912-3',
            'email': 'ana.fernandez@email.com',
            'phone': '987654322',
            'address': 'Calle Falsa 456, Valparaíso',
            'username': 'afernandez',
            'password': 'cliente456'
        },
        {
            'name': 'Luis',
            'last_name_p': 'Torres',
            'last_name_m': 'Vargas',
            'rut': '14567891-2',
            'email': 'luis.torres@email.com',
            'phone': '956789124',
            'address': 'Los Álamos 789, Viña del Mar',
            'username': 'ltorres',
            'password': 'cliente789'
        }
    ]

    for client_data in clients_data:
        client, created = Client.objects.get_or_create(
            username=client_data['username'],
            defaults=client_data
        )
        if created:
            print(f"✅ Cliente {client.full_name} creado")
        else:
            print(f"⚠️ Cliente {client.full_name} ya existe")

    print("\nCreando reservas de ejemplo...")
    # Crear algunas reservas de ejemplo
    try:
        client1 = Client.objects.get(username='pmartinez')
        cabin1 = Cabin.objects.get(id=1)
        collaborator1 = Collaborator.objects.get(username='jgonzalez')
        
        reservation, created = Reservation.objects.get_or_create(
            client=client1,
            cabin=cabin1,
            check_in_date=date.today() + timedelta(days=15),
            check_out_date=date.today() + timedelta(days=17),
            defaults={
                'collaborator': collaborator1,
                'guests': 2,
                'price_per_night': cabin1.price_per_night,
                'status': 'CONFIRMADA'
            }
        )
        if created:
            print(f"✅ Reserva de ejemplo creada")
        else:
            print(f"⚠️ Reserva de ejemplo ya existe")
    except Exception as e:
        print(f"❌ Error creando reserva: {e}")

    print("\n🎉 Datos de prueba creados exitosamente!")
    print("\n📋 Credenciales de prueba:")
    print("\n👥 CLIENTES:")
    print("  Usuario: pmartinez | Contraseña: cliente123")
    print("  Usuario: afernandez | Contraseña: cliente456")
    print("  Usuario: ltorres | Contraseña: cliente789")
    print("\n👨‍💼 COLABORADORES:")
    print("  Usuario: jgonzalez | Contraseña: admin123 (Admin)")
    print("  Usuario: mrodriguez | Contraseña: emp123 (Empleado)")
    print("  Usuario: clopez | Contraseña: emp456 (Empleado)")


if __name__ == "__main__":
    create_sample_data()