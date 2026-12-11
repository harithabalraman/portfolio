from django.urls import path

from . import views


urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("profile/", views.dashboard_profile, name="dashboard_profile"),
    path("<slug:section>/add/", views.dashboard_create, name="dashboard_create"),
    path(
        "<slug:section>/<int:pk>/edit/",
        views.dashboard_edit,
        name="dashboard_edit",
    ),
    path(
        "<slug:section>/<int:pk>/delete/",
        views.dashboard_delete,
        name="dashboard_delete",
    ),
    path("<slug:section>/", views.dashboard_section, name="dashboard_section"),
]
