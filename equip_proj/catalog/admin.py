from django.contrib import admin
from .models import Site, Workshop, EquipmentType, Equipment, PassportFile

class PassportInline(admin.TabularInline):
    model = PassportFile
    extra = 1

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "site", "workshop", "serial_number")
    search_fields = ("name", "serial_number")
    list_filter = ("type", "site")
    inlines = [PassportInline]

admin.site.register(Site)
admin.site.register(Workshop)
admin.site.register(EquipmentType)
