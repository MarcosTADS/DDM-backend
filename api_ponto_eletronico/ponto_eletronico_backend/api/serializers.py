from rest_framework import serializers
from .models import Bolsista

class MeuUsuariaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bolsista
        fields = ['id', 'matricula', 'email', 'password']