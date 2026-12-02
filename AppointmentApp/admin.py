from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "filter"

    def lookups(self, request, model_admin):
        return [
            ("today", "Today"),
            ("upcoming", "Upcoming"),
            ("week", "This week"),
        ]

    def queryset(self, request, queryset):
        now = timezone.now()
        today = timezone.localdate()

        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gt=now)
        if self.value() == "week":
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = ("reason", "status", "appointment_date", "doctor", "patient")
    list_filter = ("status", DateAppointmentFilter, "doctor", "patient")
    list_editable = ("status",)
    search_fields = ("reason", "doctor__username", "patient__username")
    ordering = ("-appointment_date",)
    fieldsets = (
        ("Description", {
            "fields": ("reason", "prescription", "status")
        }),
        ("Date + Duration", {
            "fields": ("appointment_date", "duration_minutes")
        }),
        ("Patients/Doctors", {
            "fields": ("doctor", "patient")
        }),
        ("Planification", {
            "fields": ("created_at", "updated_at")
        }),
    )
    readonly_fields = ("created_at", "updated_at")