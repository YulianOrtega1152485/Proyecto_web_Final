from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter ,OrderingFilter
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Evento, Asistente, Inscripcion
from .serializer import EventoSerializer, AsistenteSerializer, InscripcionSerializer

class EventoViewSet(ModelViewSet):
    queryset=Evento.objects.order_by("pk")# origen del evento y el orden
    serializer_class=EventoSerializer# serilizador para leer devolver datos

    filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]# activa los filtros
    filterset_fields={"lugar":["exact"],
                       "fecha":["date__gte","date__lte"],
                      }# campos q aceptan filtro
    ordering_fields=["fecha","cupo"]# campos para ordenar
    ordering=["fecha"]
    search_fields=["nombre","descripcion"]# campos de busqueda

    @action(detail=True, methods=["get"])# genera una ruta, adicional y datail incluye un id y metodo para usarla
    def inscritos(self,request, pk=None):# self es el viewset
        evento=self.get_object()# busca el evento por el di, el viewset ya tiene ese id
        inscripciones=evento.inscripciones.order_by("pk")# trae las inscriociones de ese evento
        asistentes=Asistente.objects.filter(inscripciones__evento=evento).order_by("pk")# trae los asistentes de las inscripciones a ese evento
        pagina= self.paginate_queryset(asistentes)# lee si se refiere a una pagina en concreto
        if pagina is not None:# hay paginacion
            serializer=AsistenteSerializer(pagina, many=True)# prepara los datos de esa pagina
            return self.get_paginated_response(serializer.data)# devuelve la respuesta con los libros
        return Response(AsistenteSerializer(asistentes, many=True).data)# devuelve lo datos sin paginacion 

class AsistenteViewSet(ModelViewSet):
    queryset=Asistente.objects.order_by("pk")
    serializer_class=AsistenteSerializer

    filter_backends=[DjangoFilterBackend,SearchFilter]
    filterset_fields=["programa"]
    search_fields=["nombre"]

class InscripcionViewset(ModelViewSet):
    queryset=Inscripcion.objects.order_by("pk")
    serializer_class=InscripcionSerializer

    filter_backends=[DjangoFilterBackend,SearchFilter]
    filterset_fields=["evento","asistente","asistio"]
    
    @action(detail=True, methods=["post"],url_path="marcar-asistencia")
    def marcar_asistencia(self,request,pk=None):
        inscripcion=self.get_object()
        if inscripcion.asistio:
            return Response(
                {"asistio":["Ya asistio al evento"]},
                status=status.HTTP_400_BAD_REQUEST,         
            )
        inscripcion.asistio=True
        inscripcion.save(update_fields=["asistio"])
        return Response(self.get_serializer(inscripcion).data)