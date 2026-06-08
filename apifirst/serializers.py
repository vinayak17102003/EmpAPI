from rest_framework import serializers
from .models import Emp

class empserializer(serializers.ModelSerializer):
    class Meta:
        model = Emp
        fields = "__all__"