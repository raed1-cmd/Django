from django.urls import path
from .views import home, ListSpecialitiesView, detailSpeciality, addSpeciality

urlpatterns = [
    path('home/', home, name='homeDefault'),
    path('home/<str:name>', home, name='homePage'),
    path('specialities/', ListSpecialitiesView.as_view(), name='listSpecialities'),
    path('specialities/add/', addSpeciality, name='addSpeciality'),
    path('specialities/<int:id>/', detailSpeciality, name='detailSpeciality'),
]