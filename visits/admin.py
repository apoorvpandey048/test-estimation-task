from django.contrib import admin
from .models import Worker, Unit, Visit


@admin.register(Worker)
class WorkerAdmin(admin.ModelAdmin):
    """Admin interface for Worker model."""
    list_display = ['name', 'phone_number']
    search_fields = ['name', 'phone_number']
    list_per_page = 25


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    """Admin interface for Unit model."""
    list_display = ['name', 'worker']
    search_fields = ['name', 'worker__name']
    list_filter = ['worker']
    list_per_page = 25


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    """Admin interface for Visit model (view-only)."""
    list_display = ['unit', 'datetime', 'latitude', 'longitude', 'get_worker_name']
    search_fields = ['unit__name', 'unit__worker__name']
    list_filter = ['datetime', 'unit__worker']
    readonly_fields = ['unit', 'datetime', 'latitude', 'longitude']
    list_per_page = 25

    def get_worker_name(self, obj):
        """Display worker name in the list view."""
        return obj.unit.worker.name
    get_worker_name.short_description = 'Worker'

    def has_add_permission(self, request):
        """Disable adding visits through admin."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Disable deleting visits through admin."""
        return False
