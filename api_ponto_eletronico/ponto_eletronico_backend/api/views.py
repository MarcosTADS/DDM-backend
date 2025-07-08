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
#APP IMPORTS
from .serializers import MeuUsuariaSerializer
from .models import *



class MeuUsuarioViewSet(viewsets.ModelViewSet):
    queryset = Bolsista.objects.all()
    serializer_class = MeuUsuariaSerializer

    @api_view(['POST'])
    def login(request):
        bolsista = get_object_or_404(Bolsista, username=request.data['username'])
        if not bolsista.check_password(request.data['password']):
            return Response({'message':'Not Found'}, status=status.HTTP_400_BAD_REQUEST)
        
        token, created = Token.objects.get_or_create(user=bolsista)
        serializer = MeuUsuariaSerializer(instance=bolsista)
        return Response({'token':token.key, 'user':serializer.data})



    @action(detail=True, methods=['GET'])
    @authentication_classes([TokenAuthentication, SessionAuthentication]) #Verifica se o usuário tem um token válido
    @permission_classes([IsAuthenticated]) #Verifica se o usuário passou na validação dos métodos do @authentication_classes
    def test_token(request):
        return Response("passou para {}".format(request.user.matricula))