from rest_framework import viewsets
from .serializers import empserializer
from .models import Emp

class empviewsetsclass(viewsets.ModelViewSet):
    queryset=Emp.objects.all()
    serializer_class=empserializer
