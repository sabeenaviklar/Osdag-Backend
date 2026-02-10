from django.db import models

class State(models.Model):
    """State model for Indian states"""
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']


class District(models.Model):
    """District model with location data"""
    state = models.ForeignKey(State, on_delete=models.CASCADE, related_name='districts')
    name = models.CharField(max_length=100)
    
    # Wind data
    basic_wind_speed = models.FloatField(help_text="Basic wind speed in m/s")
    
    # Seismic data
    seismic_zone = models.CharField(max_length=10, help_text="Seismic zone (II, III, IV, V)")
    zone_factor = models.FloatField(help_text="Zone factor")
    
    # Temperature data
    max_shade_air_temp = models.FloatField(help_text="Maximum shade air temperature in °C")
    min_shade_air_temp = models.FloatField(help_text="Minimum shade air temperature in °C")
    
    def __str__(self):
        return f"{self.name}, {self.state.name}"
    
    class Meta:
        ordering = ['state__name', 'name']
        unique_together = ['state', 'name']


class BridgeDesign(models.Model):
    """Main bridge design model"""
    STRUCTURE_TYPES = [
        ('highway', 'Highway'),
        ('other', 'Other'),
    ]
    
    FOOTPATH_OPTIONS = [
        ('single', 'Single-sided'),
        ('both', 'Both'),
        ('none', 'None'),
    ]
    
    # Basic inputs
    type_of_structure = models.CharField(max_length=20, choices=STRUCTURE_TYPES)
    
    # Project location
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    district = models.ForeignKey(District, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Custom location parameters
    custom_wind_speed = models.FloatField(null=True, blank=True)
    custom_seismic_zone = models.CharField(max_length=10, null=True, blank=True)
    custom_zone_factor = models.FloatField(null=True, blank=True)
    custom_max_temp = models.FloatField(null=True, blank=True)
    custom_min_temp = models.FloatField(null=True, blank=True)
    
    # Geometric details
    span = models.FloatField(help_text="Span in meters")
    carriageway_width = models.FloatField(help_text="Carriageway width in meters")
    footpath = models.CharField(max_length=20, choices=FOOTPATH_OPTIONS)
    skew_angle = models.FloatField(help_text="Skew angle in degrees")
    
    # Additional geometry
    girder_spacing = models.FloatField(null=True, blank=True)
    num_girders = models.IntegerField(null=True, blank=True)
    deck_overhang = models.FloatField(null=True, blank=True)
    
    # Material inputs
    STEEL_GRADES = [
        ('E250', 'E250'),
        ('E350', 'E350'),
        ('E450', 'E450'),
    ]
    
    girder_steel = models.CharField(max_length=10, choices=STEEL_GRADES)
    cross_bracing_steel = models.CharField(max_length=10, choices=STEEL_GRADES)
    deck_concrete = models.CharField(max_length=10)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']