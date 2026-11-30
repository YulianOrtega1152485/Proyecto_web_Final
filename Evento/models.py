from django.db import models

# Create your models here.
class Evento(models.Model):
    nombre=models.CharField(max_length=100, blank=False, null=False)
    descripcion=models.CharField(max_length=250, blank=True, null= False)
    fecha=models.DateTimeField(blank=False,null=False)
    lugar=models.CharField(max_length=300)
    cupo= models.PositiveIntegerField(blank=False, null=False)

    class Meta:
        ordering= ["fecha"]

    def __str__(self):
        return f"{self.nombre}-{self.fecha}-{self.lugar}"
