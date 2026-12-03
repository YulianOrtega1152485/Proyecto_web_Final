from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter ,OrderingFilter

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