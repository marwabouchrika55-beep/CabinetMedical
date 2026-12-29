
from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Specialty
from .models import Patient
from django.shortcuts import get_object_or_404
from AppointmentApp.models import Appointment
from django.contrib.auth.mixins import LoginRequiredMixin


def Home(request, name):
    return HttpResponse(f'Hello, {name}!')



class ListSpecialtyView(ListView):
    model = Specialty
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'


def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')

    return render(
        request,
        'accounts/details_specialty.html',
        {'specialty': specialty}
    )



class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')



class UpdateSpecialtyView(UpdateView):
    model = Specialty
    fields = ['name']
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')



class DeleteSpecialtyView(DeleteView):
    model = Specialty
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')



class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'



class MesRdvs(LoginRequiredMixin, ListView):
    model = Appointment
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'

    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient, pk=self.kwargs['user_id']
        )
        return Appointment.objects.filter(
            patient=self.patient
        ).select_related('doctor')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context
