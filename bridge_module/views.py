from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import State, District, BridgeDesign
from .serializers import (
    StateSerializer, DistrictSerializer, BridgeDesignSerializer,
    GeometryCalculationSerializer
)


class StateViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for listing states"""
    queryset = State.objects.all()
    serializer_class = StateSerializer
    permission_classes = [AllowAny]


class DistrictViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for listing districts"""
    queryset = District.objects.all()
    serializer_class = DistrictSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = District.objects.all()
        state_id = self.request.query_params.get('state_id', None)
        if state_id is not None:
            queryset = queryset.filter(state_id=state_id)
        return queryset
    
    @action(detail=True, methods=['get'])
    def location_data(self, request, pk=None):
        """Get complete location data for a district"""
        district = self.get_object()
        data = {
            'state': district.state.name,
            'district': district.name,
            'basic_wind_speed': district.basic_wind_speed,
            'seismic_zone': district.seismic_zone,
            'zone_factor': district.zone_factor,
            'max_shade_air_temp': district.max_shade_air_temp,
            'min_shade_air_temp': district.min_shade_air_temp,
        }
        return Response(data)


class BridgeDesignViewSet(viewsets.ModelViewSet):
    """ViewSet for bridge designs"""
    queryset = BridgeDesign.objects.all()
    serializer_class = BridgeDesignSerializer
    permission_classes = [AllowAny]


@api_view(['POST'])
def calculate_geometry(request):
    """Calculate geometry parameters"""
    serializer = GeometryCalculationSerializer(data=request.data)
    
    if serializer.is_valid():
        return Response({
            'success': True,
            'data': serializer.validated_data
        })
    else:
        return Response({
            'success': False,
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_material_options(request):
    """Get available material options"""
    data = {
        'steel_grades': ['E250', 'E350', 'E450'],
        'concrete_grades': [
            'M25', 'M30', 'M35', 'M40', 'M45', 'M50', 'M55', 'M60'
        ],
    }
    return Response(data)