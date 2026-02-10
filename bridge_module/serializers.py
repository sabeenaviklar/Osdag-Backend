from rest_framework import serializers
from .models import State, District, BridgeDesign


class DistrictSerializer(serializers.ModelSerializer):
    """Serializer for District model"""
    state_name = serializers.CharField(source='state.name', read_only=True)
    
    class Meta:
        model = District
        fields = [
            'id', 'name', 'state', 'state_name',
            'basic_wind_speed', 'seismic_zone', 'zone_factor',
            'max_shade_air_temp', 'min_shade_air_temp'
        ]


class StateSerializer(serializers.ModelSerializer):
    """Serializer for State model"""
    districts = DistrictSerializer(many=True, read_only=True)
    
    class Meta:
        model = State
        fields = ['id', 'name', 'districts']


class BridgeDesignSerializer(serializers.ModelSerializer):
    """Serializer for BridgeDesign model"""
    
    class Meta:
        model = BridgeDesign
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
    
    def validate_span(self, value):
        if value < 5 or value > 100:
            raise serializers.ValidationError("Outside the software range.")
        return value
    
    def validate_carriageway_width(self, value):
        if value < 3 or value > 50:
            raise serializers.ValidationError("Outside the software range.")
        return value
    
    def validate_skew_angle(self, value):
        if value > 20:
            raise serializers.ValidationError(
                "IRC 24 (2010) requires detailed analysis for skew angles > 20°"
            )
        return value


class GeometryCalculationSerializer(serializers.Serializer):
    """Serializer for geometry calculation"""
    carriageway_width = serializers.FloatField(required=True)
    girder_spacing = serializers.FloatField(required=False, allow_null=True)
    num_girders = serializers.IntegerField(required=False, allow_null=True)
    deck_overhang = serializers.FloatField(required=False, allow_null=True)
    changed_field = serializers.CharField(required=True)
    
    def validate(self, data):
        carriageway_width = data['carriageway_width']
        overall_width = carriageway_width + 5
        changed_field = data['changed_field']
        
        girder_spacing = data.get('girder_spacing')
        num_girders = data.get('num_girders')
        deck_overhang = data.get('deck_overhang')
        
        # Calculate based on which field changed
        if changed_field == 'girder_spacing' and girder_spacing is not None:
            if num_girders is not None:
                deck_overhang = overall_width - (girder_spacing * num_girders)
            elif deck_overhang is not None:
                num_girders = int((overall_width - deck_overhang) / girder_spacing)
        
        elif changed_field == 'num_girders' and num_girders is not None:
            if girder_spacing is not None:
                deck_overhang = overall_width - (girder_spacing * num_girders)
            elif deck_overhang is not None:
                girder_spacing = (overall_width - deck_overhang) / num_girders
        
        elif changed_field == 'deck_overhang' and deck_overhang is not None:
            if girder_spacing is not None:
                num_girders = int((overall_width - deck_overhang) / girder_spacing)
            elif num_girders is not None:
                girder_spacing = (overall_width - deck_overhang) / num_girders
        
        # Validate constraints
        errors = {}
        
        if girder_spacing and girder_spacing >= overall_width:
            errors['girder_spacing'] = 'Must be less than overall bridge width'
        
        if deck_overhang and deck_overhang >= overall_width:
            errors['deck_overhang'] = 'Must be less than overall bridge width'
        
        if errors:
            raise serializers.ValidationError(errors)
        
        data['girder_spacing'] = round(girder_spacing, 1) if girder_spacing else None
        data['num_girders'] = num_girders
        data['deck_overhang'] = round(deck_overhang, 1) if deck_overhang else None
        data['overall_width'] = overall_width
        
        return data