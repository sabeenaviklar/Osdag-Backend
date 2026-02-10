from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StateViewSet, DistrictViewSet, BridgeDesignViewSet,
    calculate_geometry, get_material_options
)

router = DefaultRouter()
router.register(r'states', StateViewSet, basename='state')
router.register(r'districts', DistrictViewSet, basename='district')
router.register(r'designs', BridgeDesignViewSet, basename='design')

urlpatterns = [
    path('', include(router.urls)),
    path('calculate-geometry/', calculate_geometry, name='calculate-geometry'),
    path('material-options/', get_material_options, name='material-options'),
]