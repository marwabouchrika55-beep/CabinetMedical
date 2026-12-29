from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import (
    Home,
    ListSpecialtyView,
    DetailsSpecialty,
    AddSpecialtyView,
    UpdateSpecialtyView,
    DeleteSpecialtyView,
    ListPatient,
    MesRdvs,
)

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),

    path('specialties/', ListSpecialtyView.as_view(), name='listSpecialties'),

    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),

    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),

    path('specialties/update/<int:pk>/', UpdateSpecialtyView.as_view(), name='updateSpecialty'),

    path('specialities/<int:pk>/update/', UpdateSpecialtyView.as_view(), name='updateSpeciality'),

    path('specialties/delete/<int:pk>/', DeleteSpecialtyView.as_view(), name='deleteSpecialty'),

    path('patients/', ListPatient.as_view(), name='listepatients'),

    path('patients/<int:user_id>/rendezvous',MesRdvs.as_view(),name='listeRendezVousByPatient'),

    path('login/',LoginView.as_view(template_name='accounts/login_form.html'),name='login'),

    path('logout/',LogoutView.as_view(),name='logout'),
]
