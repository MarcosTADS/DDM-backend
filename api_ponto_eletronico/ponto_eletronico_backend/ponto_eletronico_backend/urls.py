
from django.contrib import admin
from django.urls import path, re_path, include
#DRF IMPORTS
from rest_framework.routers import DefaultRouter 
#APP IMPORTS
from api import views

router = DefaultRouter()
router.register(r'bolsistas', views.BolsistaViewSet, basename='bolsista')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', views.LoginView.as_view(), name='login'),
    path('api/', include(router.urls)),
]
