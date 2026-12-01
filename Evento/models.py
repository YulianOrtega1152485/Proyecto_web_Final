from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
# Create your models here.
class Evento(models.Model):
    nombre=models.CharField(max_length=100, blank=False, null=False)
    descripcion=models.CharField(max_length=250, blank=True, null= False)
    fecha=models.DateTimeField(blank=False,null=False)
    lugar=models.CharField(max_length=300)
    cupo= models.PositiveIntegerField(blank=False, null=False, validators=[MinValueValidator(1)])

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

class Inscripcion(models.Model):
    evento=models.ForeignKey(Evento,on_delete=models.PROTECT, related_name='inscripciones' ,blank=False, null=False)
    asistente=models.ForeignKey(Asistente,on_delete=models.PROTECT, related_name='inscripciones', blank=False, null=False)
    fecha_inscripcion=models.DateField(auto_now_add=True)
    asistio=models.BooleanField(default=False)

    class Meta:
        constraints=[models.UniqueConstraint(fields=['asistente','evento'], name="inscripcion_eventos_asistente_unico")]

    #Por si se puden insertar inscripciones por el Admin de Django
    #def clean(self):
    #    if self.evento_id is not None and self.asistente_id is not None:
    #        existe_inscripcion= Inscripcion.objects.filter(
    #            evento=self.evento_id,
    #            asistente=self.asistente_id
    #        ).exclude(pk=self.pk).exists()
    #       if existe_inscripcion:
    #           raise ValidationError("Lo siento ya estas inscrito a este evento")
    #
    #        evento= Evento.objects.filter(pk=self.evento_id).first()
    #        if evento is None:
    #            return
    #        if not self._state.adding:
    #            evento_anterior_id=Inscripcion.objects.filter(pk=self.pk).values_list("evento_id",flat=True)
    #            if evento_anterior_id ==self.evento_id:
    #                return
    #
    #        if evento.inscripciones.count()>=evento.cupo:
    #            raise ValidationError("Lo siento no hay cupo en este evento")
        
    
    def __str__(self):
        return f"{self.evento.nombre}-{self.asistente.nombre}"