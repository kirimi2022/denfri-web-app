from django.contrib import admin
from .models import Vehicle, ImportRequest

# Register your models here.


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'fuel_type', 'body_type']
    search_fields = ['name', 'body_type']
    list_filter = ['fuel_type', 'body_type']


@admin.register(ImportRequest)
class ImportRequestAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'phone', 'make', 'model', 'budget_kes', 'status', 'created_at']
    search_fields = ['full_name', 'phone', 'email', 'make', 'model']
    list_filter = ['status', 'vehicle_type', 'location', 'created_at']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'phone', 'location', 'user')
        }),
        ('Vehicle Details', {
            'fields': ('vehicle_type', 'make', 'model', 'min_year', 'max_year', 'fuel_type')
        }),
        ('Budget & Notes', {
            'fields': ('budget_kes', 'notes')
        }),
        ('Status & Timestamps', {
            'fields': ('status', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    date_hierarchy = 'created_at'

