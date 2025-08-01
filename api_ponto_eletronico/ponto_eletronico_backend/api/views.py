#DJANGO IMPORTS
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.contrib.auth import authenticate, login
from django.views import View
#DRF IMPORTS
from rest_framework.decorators import authentication_classes, permission_classes, api_view, action
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.permissions import IsAuthenticated  
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import viewsets,status
from rest_framework.views import APIView
#APP IMPORTS
from .serializers import BolsistaSerializer
from .models import Bolsista


class LoginView(APIView):
    permission_classes = [] 
    authentication_classes = []

    def post(self, request):
        matricula = request.data.get('matricula')
        password = request.data.get('password')

        if not matricula or not password:
            return Response({'error': 'Matrícula e senha são obrigatórios.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            bolsista = Bolsista.objects.get(matricula=matricula)
        except Bolsista.DoesNotExist:
            return Response({'error': 'Credenciais inválidas.'}, status=status.HTTP_404_NOT_FOUND)
        
        if not bolsista.check_password(password):
            return Response({'error': 'Credenciais inválidas.'}, status=status.HTTP_404_NOT_FOUND)
        
        token, created = Token.objects.get_or_create(user=bolsista)
        serializer = BolsistaSerializer(instance=bolsista)

        return Response({
            'token': token.key, 
            'user': serializer.data
        })

class BolsistaViewSet(viewsets.ModelViewSet):
    queryset = Bolsista.objects.all()
    serializer_class = BolsistaSerializer
    permission_classes = [IsAuthenticated] 
