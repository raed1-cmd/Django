from django.shortcuts import render, redirect
from django.http import Http404
from django.views.generic import ListView
from .models import Speciality
from .forms import SpecialityForm


def home(req, name="3A26"):
    return render(req, "accounts/home.html", {"name": name})


class ListSpecialitiesView(ListView):
    model = Speciality
    template_name = "accounts/liste.html"
    context_object_name = "specialities"


def detailSpeciality(req, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        liste_doc = speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("Speciality not found")
    return render(req, "accounts/detail_speciality.html",
                  {"spec": speciality, "liste": liste_doc})


def addSpeciality(req):
    if req.method == "POST":
        form = SpecialityForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect("listSpecialities")
    else:
        form = SpecialityForm()
    return render(req, "accounts/form.html", {"form": form})