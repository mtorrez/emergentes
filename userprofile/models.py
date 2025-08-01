from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLES = (
        ('Administrativo', 'Administrativo'),
        ('Docente', 'Docente'),
        ('Estudiante', 'Estudiante'),
    )

    nombre = models.CharField(max_length=100)
    paterno = models.CharField(max_length=100)
    materno = models.CharField(max_length=100)
    celular = models.CharField(max_length=20)
    rol = models.CharField(max_length=20, choices=ROLES, default='Estudiante')

    def __str__(self):
        return f"{self.username} ({self.rol})"
