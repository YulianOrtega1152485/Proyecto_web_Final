from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.
class Evento(models.Model):
    nombre=models.CharField(max_length=100, blank=False, null=False)
    descripcion=models.CharField(max_length=250, blank=True, null= False)
    fecha=models.DateTimeField(blank=False,null=False)
    lugar=models.CharField(max_length=300)
    cupo= models.PositiveIntegerField(blank=False, null=False)

    class Meta:
        ordering= ["fecha"]
        constraints=[models.CheckConstraint(condition=models.Q(cupo__gt=0), name='Evento_cupo_minimo_1',
                                           violation_error_message="El cupo debe ser SUPERIOR a 0")]
    # Por si se puden insertar eventos por el Admin de Django
    #def clean(self):
    #   if(self.cupo==0):
    #        raise ValidationError({'cupo':"El cupo debe ser SUPERIOR a 0"})

    def __str__(self):
        return f"{self.nombre}-{self.fecha}-{self.lugar}"

class Asistente(models.Model):
    nombre=models.CharField(max_length=100, blank=False, null=False)
    correo=models.EmailField(max_length=100, blank=False, null=False, unique=True)
    programa= models.CharField(max_length=120, blank=False, null=False)

    def __str__(self):
        return self.nombre