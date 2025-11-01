import requests
import json
from datetime import datetime
from django.conf import settings
from .models import State, District, MGNREGAPerformance

def fetch_mgnrega_data(api_key, state_code=None, district_code=None, year=None, month=None):
    """
    Fetch MGNREGA data from the API
    
    Args:
        api_key (str): API key for data.gov.in
        state_code (str, optional): State code to filter by
        district_code (str, optional): District code to filter by
        year (int, optional): Year to fetch data for
        month (int, optional): Month to fetch data for (1-12)
        
    Returns:
        list: List of records from the API
    ""
    base_url = "https://api.data.gov.in/resource/ee03643a-ee4c-48c2-ac30-9f2ff26ab722"
    
    # Build the query parameters
    params = {
        'api-key': api_key,
        'format': 'json',
        'limit': 1000  # Adjust based on API limits
    }
    
    # Add filters if provided
    if state_code:
        params['filters[state_code]'] = state_code
    if district_code:
        params['filters[district_code]'] = district_code
    if year:
        params['filters[year]'] = year
    if month:
        params['filters[month]'] = month
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get('records', [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return []

def update_states_and_districts(api_key):
    """
    Update states and districts from the API
    """
    # Fetch all records to get unique states and districts
    records = fetch_mgnrega_data(api_key)
    
    if not records:
        print("No records found in the API response")
        return False
    
    # Create a set of unique states
    states = {}
    for record in records:
        state_code = record.get('state_code')
        if state_code and state_code not in states:
            states[state_code] = {
                'name': record.get('state_name'),
                'code': state_code
            }
    
    # Create or update states
    for state_data in states.values():
        State.objects.update_or_create(
            code=state_data['code'],
            defaults={'name': state_data['name']}
        )
    
    # Create a set of unique districts with their states
    districts = {}
    for record in records:
        district_code = record.get('district_code')
        state_code = record.get('state_code')
        
        if district_code and state_code and state_code in states:
            district_key = f"{state_code}_{district_code}"
            if district_key not in districts:
                districts[district_key] = {
                    'name': record.get('district_name'),
                    'code': district_code,
                    'state_code': state_code
                }
    
    # Create or update districts
    for district_data in districts.values():
        try:
            state = State.objects.get(code=district_data['state_code'])
            District.objects.update_or_create(
                code=district_data['code'],
                defaults={
                    'name': district_data['name'],
                    'state': state
                }
            )
        except State.DoesNotExist:
            print(f"State not found for district: {district_data}")
    
    return True

def update_performance_data(api_key, year=None, month=None):
    """
    Update MGNREGA performance data for all districts
    """
    # If year and month are not provided, use the current month and year
    now = datetime.now()
    if not year:
        year = now.year
    if not month:
        month = now.month
    
    # Fetch all districts
    districts = District.objects.all().select_related('state')
    
    for district in districts:
        # Fetch data for this district
        records = fetch_mgnrega_data(
            api_key=api_key,
            state_code=district.state.code,
            district_code=district.code,
            year=year,
            month=month
        )
        
        if not records:
            print(f"No data found for {district.name}, {district.state.name} - {month}/{year}")
            continue
        
        # Aggregate data (in case there are multiple records for the same district)
        aggregated = {
            'total_job_cards': 0,
            'total_households_worked': 0,
            'total_person_days': 0,
            'sc_workforce': 0,
            'st_workforce': 0,
            'women_workforce': 0,
            'total_works_taken': 0,
            'works_completed': 0,
            'works_in_progress': 0,
            'total_funds_received': 0,
            'total_expenditure': 0
        }
        
        # Sum up values from all records
        for record in records:
            for key in aggregated.keys():
                value = record.get(key, 0) or 0
                if isinstance(value, (int, float)):
                    aggregated[key] += value
        
        # Calculate percentages for workforce
        total_workforce = aggregated['total_person_days'] or 1  # Avoid division by zero
        aggregated['sc_workforce'] = round((aggregated['sc_workforce'] / total_workforce) * 100, 2)
        aggregated['st_workforce'] = round((aggregated['st_workforce'] / total_workforce) * 100, 2)
        aggregated['women_workforce'] = round((aggregated['women_workforce'] / total_workforce) * 100, 2)
        
        # Create or update the performance record
        MGNREGAPerformance.objects.update_or_create(
            district=district,
            year=year,
            month=month,
            defaults=aggregated
        )
        
        print(f"Updated data for {district.name}, {district.state.name} - {month}/{year}")
    
    return True

def update_all_data(api_key):
    """
    Update all data (states, districts, and performance)
    """
    print("Updating states and districts...")
    if not update_states_and_districts(api_key):
        print("Failed to update states and districts")
        return False
    
    print("\nUpdating performance data...")
    if not update_performance_data(api_key):
        print("Failed to update performance data")
        return False
    
    print("\nData update completed successfully!")
    return True
