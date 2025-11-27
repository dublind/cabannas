from django.contrib import admin
from .models import Client, Collaborator, Cabin, Reservation, Payment, Receipt


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'rut', 'email', 'phone', 'username', 'active', 'created_at']
    list_filter = ['active', 'created_at']
    search_fields = ['name', 'last_name_p', 'last_name_m', 'rut', 'email', 'username']
    list_editable = ['active']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Collaborator)
class CollaboratorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'rut', 'email', 'role', 'username', 'active', 'created_at']
    list_filter = ['role', 'active', 'created_at']
    search_fields = ['name', 'last_name_p', 'last_name_m', 'rut', 'email', 'username']
    list_editable = ['role', 'active']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Cabin)
class CabinAdmin(admin.ModelAdmin):
    list_display = ['id', 'capacity', 'price_per_night', 'status', 'created_at']
    list_filter = ['status', 'capacity']
    search_fields = ['description']
    list_editable = ['status', 'price_per_night']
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
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'reservation', 'payment_method', 'amount', 
                   'status', 'payment_date']
    list_filter = ['payment_method', 'status', 'payment_date']
    search_fields = ['reservation__client__name', 'transaction_reference']
    date_hierarchy = 'payment_date'
    readonly_fields = ['payment_date']


@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = ['id', 'client_name', 'cabin_id', 'payment_method', 
                   'total', 'issue_date']
    list_filter = ['payment_method', 'issue_date']
    search_fields = ['client_name', 'cabin_id']
    date_hierarchy = 'issue_date'
    readonly_fields = ['issue_date']
