from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from django.db.models import Q
from .models import Equipment, EquipmentType, PassportFile
from .forms import EquipmentForm, PassportForm

def index(request):
    return redirect("equipment_list")

class EquipmentListView(ListView):
    model = Equipment
    template_name = "catalog/equipment_list.html"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related("type","site","workshop")
        q = self.request.GET.get("q","").strip()
        type_id = self.request.GET.get("type")
        site_id = self.request.GET.get("site")
        if type_id:
            qs = qs.filter(type_id=type_id)
        if site_id:
            qs = qs.filter(site_id=site_id)
        if q:
            qs = qs.filter(
                Q(name__icontains=q) |
                Q(serial_number__icontains=q) |
                Q(attributes__icontains=q)
            )
        return qs.order_by("name")

def equipment_detail(request, pk):
    eq = get_object_or_404(Equipment, pk=pk)
    passport_form = PassportForm()
    return render(request, "catalog/equipment_detail.html", {"equipment":eq, "passport_form":passport_form})

def equipment_create(request):
    if request.method == "POST":
        form = EquipmentForm(request.POST)
        if form.is_valid():
            eq = form.save()
            # проверить файлы паспорта
            for f in request.FILES.getlist("passports"):
                PassportFile.objects.create(equipment=eq, file=f)
            return redirect("equipment_detail", pk=eq.pk)
    else:
        form = EquipmentForm()
    types = EquipmentType.objects.all()
    return render(request, "catalog/equipment_form.html", {"form":form, "types":types})

def equipment_edit(request, pk):
    eq = get_object_or_404(Equipment, pk=pk)
    if request.method == "POST":
        form = EquipmentForm(request.POST, instance=eq)
        if form.is_valid():
            eq = form.save()
            # новые файлы
            for f in request.FILES.getlist("passports"):
                PassportFile.objects.create(equipment=eq, file=f)
            return redirect("equipment_detail", pk=eq.pk)
    else:
        form = EquipmentForm(instance=eq, initial={"attributes_json": __import__("json").dumps(eq.attributes)})
    types = EquipmentType.objects.all()
    return render(request, "catalog/equipment_form.html", {"form":form, "eq":eq, "types":types})

def passport_delete(request, pk):
    p = get_object_or_404(PassportFile, pk=pk)
    eq_pk = p.equipment.pk
    p.file.delete(save=False)
    p.delete()
    return redirect("equipment_detail", pk=eq_pk)

def equipment_delete(request, pk):
    eq = get_object_or_404(Equipment, pk=pk)
    eq.delete()
    return redirect("equipment_list")
