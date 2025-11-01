from django.core.management.base import BaseCommand
from dashboard.models import State, District, MGNREGAPerformance
import random


class Command(BaseCommand):
    help = 'Add Gujarat state with districts and sample MGNREGA data'

    def handle(self, *args, **kwargs):
        # Create Gujarat state
        state, created = State.objects.get_or_create(
            code='GJ',
            defaults={'name': 'Gujarat'}
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Created state: {state.name}'))
        else:
            self.stdout.write(self.style.WARNING(f'State already exists: {state.name}'))

        # List of districts in Gujarat
        districts = [
            'Ahmedabad', 'Amreli', 'Anand', 'Aravalli', 'Banaskantha', 'Bharuch',
            'Bhavnagar', 'Botad', 'Chhota Udaipur', 'Dahod', 'Dang', 'Devbhoomi Dwarka',
            'Gandhinagar', 'Gir Somnath', 'Jamnagar', 'Junagadh', 'Kheda', 'Kutch',
            'Mahisagar', 'Mehsana', 'Morbi', 'Narmada', 'Navsari', 'Panchmahal',
            'Patan', 'Porbandar', 'Rajkot', 'Sabarkantha', 'Surat', 'Surendranagar',
            'Tapi', 'Vadodara', 'Valsad'
        ]

        # Create districts
        for idx, district_name in enumerate(districts):
            district, created = District.objects.get_or_create(
                code=f'GJ{idx+1:02d}',
                defaults={
                    'name': district_name,
                    'state': state
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created district: {district.name}'))
                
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
                self.stdout.write(self.style.WARNING(f'District already exists: {district.name}'))

        self.stdout.write(self.style.SUCCESS('\n✅ Gujarat data added successfully!'))
        self.stdout.write(self.style.SUCCESS('You can now:'))
        self.stdout.write(self.style.SUCCESS('1. Go to http://127.0.0.1:8000/'))
        self.stdout.write(self.style.SUCCESS('2. Select "Gujarat" as the state'))
        self.stdout.write(self.style.SUCCESS('3. Select any district to view the dashboard'))
