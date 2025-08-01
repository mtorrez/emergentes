from django.urls import path

from . import views


urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('admin/', views.dashboard_admin, name='dashboard_admin'),
    path('docente/', views.dashboard_docente, name='dashboard_docente'),
    path('estudiante/', views.dashboard_estudiante, name='dashboard_estudiante'),
]
