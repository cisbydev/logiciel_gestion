from django.urls import path
from . import views

urlpatterns = [
    path("", views.index_view, name="index_views"),
    path("add_product/", views.add_product, name="add_product"),
    # Ajout du slash avant <int:id_product>
    path("edit_product/<int:id_product>/", views.edit_product, name="edit_product"),
    path("delete_product/<int:id_product>/", views.delete_product, name="delete_product"),
    path("sell/", views.make_sale, name="make_sale"),
    path("receipt/<int:id_sale>/", views.receipt_view, name="receipt_view"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
]