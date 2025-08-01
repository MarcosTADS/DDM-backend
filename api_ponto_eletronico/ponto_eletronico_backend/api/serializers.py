from rest_framework import serializers
from .models import Bolsista, Ponto, JornadaDiaria

class BolsistaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bolsista
        fields = ['id', 'matricula', 'email', 'first_name', 'last_name', 'telefone', 'password']
        extra_kwargs = {
            'password': {'write_only': True} 
        }

    def create(self, validated_data):
        user = Bolsista.objects.create_user(**validated_data)
        return user