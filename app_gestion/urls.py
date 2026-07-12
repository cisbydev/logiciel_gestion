from django.urls import path
from .import views


urlpatterns = [
    path("", views.index_view, name="index_views"),
    path("add_product/", views.add_product, name="add_product"),
    path("edit_product<int:id_product>/", views.edit_product, name="edit_product"),
    path("delete_product<int:id_product>/", views.delete_product, name="delete_product"),
]
