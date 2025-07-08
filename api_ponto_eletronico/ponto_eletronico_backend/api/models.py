from django.db import models
from django.contrib.auth.models import AbstractUser

class Bolsista(AbstractUser):
    matricula = models.CharField(max_length=14 ,unique=True)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=11)

    USERNAME_FIELD = 'matricula'
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.matricula

class Ponto(models.Model):
    bolsista = models.ForeignKey(Bolsista, on_delete=models.CASCADE)
    data_hora_do_ponto = models.DateTimeField(auto_now_add=True) 
    eh_entrada = models.BooleanField(default=True)   

    def __str__(self):
        return f"Matrícula:  {self.bolsista.matricula} - Data: {self.data_hora_do_ponto.date()} - Tipo : {'Entrada' if self.eh_entrada else 'Saída'} Hora: {self.data_hora_do_ponto.time()}" 

class JornadaDiaria(models.Model):
    bolsista = models.ForeignKey(Bolsista, on_delete=models.CASCADE)
    data_hora_do_registro = models.DateTimeField(auto_now_add=True)
    horas_trabalhadas = models.DecimalField(decimal_places=2, max_digits=3,null=True, blank=True)
    
    def __str__(self):
        return f"Matrícula:  {self.bolsista.matricula} - Data: {self.data_hora_do_registro.date()} - Horas trabalhadas: {self.horas_trabalhadas}" 

