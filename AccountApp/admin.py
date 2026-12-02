from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Speciality
from AppointmentApp.models import Appointment


class AppointmentStacked(admin.StackedInline):
    # Utilise admin.TabularInline pour un affichage en tableau
    model = Appointment
    extra = 1


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "first_name", "last_name", "email", "is_staff", "is_active")
    search_fields = ("username", "first_name", "last_name", "email")
    list_filter = ("is_staff", "is_active")

    # Formulaire de modification
    fieldsets = (
        (None, {
            "fields": ("username", "password")
        }),
        ("Informations personnelles", {
            "fields": ("first_name", "last_name", "email")
        }),
        ("Permissions", {
            "fields": ("is_staff", "is_active", "user_permissions")
        }),
        ("Dates importantes", {
            "fields": ("date_joined",)
        }),
    )

    # Formulaire de création
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "password1", "password2"),
        }),
    )

    filter_horizontal = ("user_permissions",)


@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")
    search_fields = ("name",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "license_number", "phone")
    search_fields = ("username", "first_name", "last_name", "license_number")
    filter_horizontal = ("specialities",)
    inlines = [AppointmentStacked]


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "national_id", "phone", "birth_date")
    search_fields = ("username", "first_name", "last_name", "national_id")
    list_filter = ("birth_date",)
    inlines = [AppointmentStacked]