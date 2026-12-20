from django.contrib import admin
from django.urls import path

from alumnos_app import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login", views.login),
    path("logout", views.logout),
]
