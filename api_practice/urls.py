from rest_framework import routers
from django.contrib import admin
from django.urls import path,include
from apifirst.empviewset import empviewsetsclass

router = routers.DefaultRouter()
router.register(r'Emp',empviewsetsclass)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/',include(router.urls)),
]
