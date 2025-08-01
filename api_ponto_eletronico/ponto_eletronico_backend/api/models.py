from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class BolsistaManager(BaseUserManager):
    def create_user(self, matricula, password, **extra_fields):
        if not matricula:
            raise ValueError('A matrícula deve ser informada')
        
        user = self.model(matricula=matricula, **extra_fields)
        user.set_password(password) 
        user.save(using=self._db)
        return user

    def create_superuser(self, matricula, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(matricula, password, **extra_fields)

class Bolsista(AbstractUser):
    username = None 

    matricula = models.CharField(max_length=14 ,unique=True)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=11)

    USERNAME_FIELD = 'matricula'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'email'] 

    objects = BolsistaManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.matricula})"

class Ponto(models.Model):
    bolsista = models.ForeignKey(Bolsista, on_delete=models.CASCADE, related_name='pontos')
    data_hora_do_ponto = models.DateTimeField(auto_now_add=True) 
    eh_entrada = models.BooleanField(default=True)   

    def __str__(self):
        return f"Matrícula:  {self.bolsista.matricula} - Data: {self.data_hora_do_ponto.date()} - Tipo : {'Entrada' if self.eh_entrada else 'Saída'} Hora: {self.data_hora_do_ponto.time()}" 

class JornadaDiaria(models.Model):
    bolsista = models.ForeignKey(Bolsista, on_delete=models.CASCADE, related_name='jornadas')
    data_hora_do_registro = models.DateTimeField(auto_now_add=True)
    horas_trabalhadas = models.DecimalField(decimal_places=2, max_digits=4,null=True, blank=True)
    
    def __str__(self):
        return f"Matrícula:  {self.bolsista.matricula} - Data: {self.data_hora_do_registro.date()} - Horas trabalhadas: {self.horas_trabalhadas}" 

