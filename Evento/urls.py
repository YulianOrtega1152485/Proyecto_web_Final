from rest_framework.routers import DefaultRouter

from  .views import *

router=DefaultRouter()
router.register("eventos",EventoViewSet)
router.register("asistentes",AsistenteViewSet)
router.register("inscripciones", InscripcionViewset)

urlpatterns=router.urls
