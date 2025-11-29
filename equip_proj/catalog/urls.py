from django.urls import path
from . import views

urlpatterns = [
    path("", views.EquipmentListView.as_view(), name="equipment_list"),
    path("equipment/add/", views.equipment_create, name="equipment_add"),
    path("equipment/<int:pk>/", views.equipment_detail, name="equipment_detail"),
    path("equipment/<int:pk>/edit/", views.equipment_edit, name="equipment_edit"),
    path("equipment/<int:pk>/delete/", views.equipment_delete, name="equipment_delete"),
    path("passport/<int:pk>/delete/", views.passport_delete, name="passport_delete"),
]
