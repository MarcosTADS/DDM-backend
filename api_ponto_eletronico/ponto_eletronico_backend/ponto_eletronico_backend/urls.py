
from django.contrib import admin
from django.urls import path, re_path, include
#DRF IMPORTS
from rest_framework.routers import DefaultRouter 
#APP IMPORTS
from api import views

router = DefaultRouter()
router.register(r'bolsista', views.MeuUsuarioViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
