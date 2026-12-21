from django.urls import path
from . import views


app_name = "pages"
urlpatterns = [
    path("", views.index, name="index"),
    path("result", views.result, name="result"),
    path("delete_restaurants", views.delete_restaurants, name="delete_restaurants"),
    path("delete_bookings", views.delete_bookings, name="delete_bookings"),
    path("delete_suppliers", views.delete_suppliers, name="delete_suppliers"),
    path("import_restaurants", views.import_restaurants, name="import_restaurants"),
    path("import_bookings", views.import_bookings, name="import_bookings"),
    path("import_suppliers", views.import_suppliers, name="import_suppliers"),
    path("export_restaurants", views.export_restaurants, name="export_restaurants"),
    path("export_bookings", views.export_bookings, name="export_bookings"),
    path("export_suppliers", views.export_suppliers, name="export_suppliers"),
]
