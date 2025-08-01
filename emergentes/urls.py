from django.contrib import admin
from django.contrib.auth import views 
from django.urls import path,include
from core.views import index,about
from userprofile.views import register_view
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('user/', include('userprofile.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('about/', about, name='about'),
]   
