from rest_framework import serializers
from .models import Evento,Inscripcion,Asistente
from django.utils import timezone
from rest_framework.fields import empty

class EventoSerializer(serializers.ModelSerializer):
    cupos_disponibles= serializers.SerializerMethodField()
    class Meta:
        model=Evento
        fields=["id","nombre","descripcion","fecha","lugar","cupo","cupos_disponibles"]

    def get_cupos_disponibles(self,obj):
        return obj.cupo-obj.inscripciones.count()
    def validate_cupo(self,obj):
        if self.instance is not None and  obj < self.instance.inscripciones.count():
            raise serializers.ValidationError(
                "El cupo no puede ser menor que el número de personas inscritas."
            )
        return obj

class AsistenteSerializer(serializers.ModelSerializer):
    class Meta:
        model=Asistente
        fields=["id","nombre","correo","programa"]

class InscripcionSerializer(serializers.ModelSerializer):
    asistente_nombre=serializers.CharField(
        source="asistente.nombre",
        read_only=True,
    )
    class Meta:
        model=Inscripcion
        fields=["id", "evento", "asistente","asistente_nombre", "fecha_inscripcion","asistio",]
        read_only_fields=["fecha_inscripcion","asistio"]

    def validate(self, datos):
        # si se esta editando usa el evento registrado en esa instancia
        evento=datos["evento"] if datos.get("evento") is not None else self.instance.evento 
        if(self.instance is None):# se esta creando
            self.validaciones(evento)
        else:#se esta editando
            #tanto el evento y la inscripcion es el mismo en la inscripcion no se valida nada
            mismoEvento=evento.id == self.instance.evento_id
            asistente=datos.get("asistente")
            if not mismoEvento or (asistente is not None and asistente.id != self.instance.asistente_id):
                if self.instance.evento.fecha<timezone.now():# q el evento no este cerrado
                    raise serializers.ValidationError({"evento":"Lo siento este evento ya se cerro"})
                self.validaciones(evento)
        return datos
    
    def validaciones(self,evento):
        if evento.fecha< timezone.now():
            raise serializers.ValidationError({"evento":"lo siento este Evento ya se cerro"})

        if  self.instance is None or evento.id != self.instance.evento_id:# si estoy editando el cambio sea inscrito y no evento
            if evento.inscripciones.count()>=evento.cupo:
                raise serializers.ValidationError({"evento":"Este Evento ya esta lleno"})

    # asignacion del error al campo asistente
    def run_validation(self, data=empty):
        try:
            return super().run_validation(data) # bloque de captura del error unique
        except serializers.ValidationError as error: # captura los errores
            if not isinstance(error.detail, dict):# comprobacion que el detalle sea un diccionario
                raise # relanza el error

            errores = error.detail.copy() # copia de los errores
            generales = errores.get("non_field_errors", [])
            duplicados = [mensaje for mensaje in generales if mensaje.code == "unique"]
            if not duplicados:
                raise

            otros = [mensaje for mensaje in generales if mensaje.code != "unique"]
            if otros:
                errores["non_field_errors"] = otros
            else:
                errores.pop("non_field_errors")

            errores.setdefault("asistente", []).extend(duplicados)
            raise serializers.ValidationError(errores) from error