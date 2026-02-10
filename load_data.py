# Load initial data for 5 cities
from bridge_module.models import State, District

# Clear existing data
District.objects.all().delete()
State.objects.all().delete()

# Maharashtra - Mumbai
maharashtra = State.objects.create(name='Maharashtra')
District.objects.create(
    state=maharashtra,
    name='Mumbai',
    basic_wind_speed=50.0,
    seismic_zone='III',
    zone_factor=0.16,
    max_shade_air_temp=38.0,
    min_shade_air_temp=16.0
)

# Delhi
delhi = State.objects.create(name='Delhi')
District.objects.create(
    state=delhi,
    name='New Delhi',
    basic_wind_speed=47.0,
    seismic_zone='IV',
    zone_factor=0.24,
    max_shade_air_temp=45.0,
    min_shade_air_temp=5.0
)

# Tamil Nadu - Chennai
tamil_nadu = State.objects.create(name='Tamil Nadu')
District.objects.create(
    state=tamil_nadu,
    name='Chennai',
    basic_wind_speed=50.0,
    seismic_zone='III',
    zone_factor=0.16,
    max_shade_air_temp=40.0,
    min_shade_air_temp=20.0
)

# Karnataka - Bangalore
karnataka = State.objects.create(name='Karnataka')
District.objects.create(
    state=karnataka,
    name='Bangalore',
    basic_wind_speed=39.0,
    seismic_zone='II',
    zone_factor=0.10,
    max_shade_air_temp=35.0,
    min_shade_air_temp=15.0
)

# West Bengal - Kolkata
west_bengal = State.objects.create(name='West Bengal')
District.objects.create(
    state=west_bengal,
    name='Kolkata',
    basic_wind_speed=50.0,
    seismic_zone='III',
    zone_factor=0.16,
    max_shade_air_temp=40.0,
    min_shade_air_temp=12.0
)

print("✅ Data loaded successfully!")
print(f"States created: {State.objects.count()}")
print(f"Districts created: {District.objects.count()}")