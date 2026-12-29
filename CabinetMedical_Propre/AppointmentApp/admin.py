
from django.contrib import admin
from django.utils import timezone
from .models import Appointment


# 1. Action pour confirmer les rendez-vous
@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


# 2. Filtre personnalisé
class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('past', 'Past'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(
                appointment_date__date=today
            )
        elif self.value() == 'upcoming':
            return queryset.filter(
                appointment_date__date__gt=today
            )
        elif self.value() == 'past':
            return queryset.filter(
                appointment_date__date__lt=today
            )

        return queryset


# 3. Configuration de l'administration
@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    actions = [confirmed_appointment]

    list_filter = (
        'status',
        'appointment_date',
        DateAppointmentFilter,
    )
