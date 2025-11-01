import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mgnrega.settings')
django.setup()

from dashboard.models import State, District, MGNREGAPerformance
import random

# Create Uttar Pradesh state
state, created = State.objects.get_or_create(
    code='UP',
    defaults={'name': 'Uttar Pradesh'}
)

if created:
    print(f"Created state: {state.name}")
else:
    print(f"State already exists: {state.name}")

# List of districts in Uttar Pradesh
districts = [
    'Agra', 'Aligarh', 'Allahabad', 'Ambedkar Nagar', 'Amethi', 'Amroha',
    'Auraiya', 'Azamgarh', 'Baghpat', 'Bahraich', 'Ballia', 'Balrampur',
    'Banda', 'Barabanki', 'Bareilly', 'Basti', 'Bhadohi', 'Bijnor',
    'Budaun', 'Bulandshahr', 'Chandauli', 'Chitrakoot', 'Deoria', 'Etah',
    'Etawah', 'Faizabad', 'Farrukhabad', 'Fatehpur', 'Firozabad', 'Gautam Buddha Nagar',
    'Ghaziabad', 'Ghazipur', 'Gonda', 'Gorakhpur', 'Hamirpur', 'Hapur',
    'Hardoi', 'Hathras', 'Jalaun', 'Jaunpur', 'Jhansi', 'Kannauj',
    'Kanpur Dehat', 'Kanpur Nagar', 'Kasganj', 'Kaushambi', 'Kheri', 'Kushinagar',
    'Lalitpur', 'Lucknow', 'Maharajganj', 'Mahoba', 'Mainpuri', 'Mathura',
    'Mau', 'Meerut', 'Mirzapur', 'Moradabad', 'Muzaffarnagar', 'Pilibhit',
    'Pratapgarh', 'Raebareli', 'Rampur', 'Saharanpur', 'Sambhal', 'Sant Kabir Nagar',
    'Shahjahanpur', 'Shamli', 'Shravasti', 'Siddharthnagar', 'Sitapur', 'Sonbhadra',
    'Sultanpur', 'Unnao', 'Varanasi'
]

# Create districts
for idx, district_name in enumerate(districts[:20]):  # Adding first 20 districts
    district, created = District.objects.get_or_create(
        code=f'UP{idx+1:02d}',
        defaults={
            'name': district_name,
            'state': state
        }
    )
    
    if created:
        print(f"Created district: {district.name}")
        
        # Add sample performance data for the last 6 months
        for month in range(1, 7):
            MGNREGAPerformance.objects.create(
                district=district,
                year=2024,
                month=month,
                total_job_cards=random.randint(5000, 15000),
                total_households_worked=random.randint(3000, 10000),
                total_person_days=random.randint(50000, 200000),
                sc_workforce=random.randint(15, 30),
                st_workforce=random.randint(5, 15),
                women_workforce=random.randint(40, 60),
                total_works_taken=random.randint(100, 500),
                works_completed=random.randint(50, 300),
                works_in_progress=random.randint(20, 150),
                total_funds_received=random.randint(10000000, 50000000),
                total_expenditure=random.randint(8000000, 45000000)
            )
    else:
        print(f"District already exists: {district.name}")

print("\n✅ Sample data populated successfully!")
print("You can now:")
print("1. Go to http://127.0.0.1:8000/")
print("2. Select 'Uttar Pradesh' as the state")
print("3. Select any district to view the dashboard")
