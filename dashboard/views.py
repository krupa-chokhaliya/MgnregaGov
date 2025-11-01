from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.generic import TemplateView
from .models import State, District, MGNREGAPerformance
import json
from datetime import datetime

class HomeView(TemplateView):
    template_name = 'dashboard/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['states'] = State.objects.all().order_by('name')
        return context

class DistrictDashboardView(TemplateView):
    template_name = 'dashboard/district.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        district_id = self.kwargs.get('district_id')
        district = get_object_or_404(District, id=district_id)
        
        # Get performance data for the last 12 months
        performances = MGNREGAPerformance.objects.filter(
            district=district
        ).order_by('-year', '-month')[:12]
        
        context['district'] = district
        context['performances'] = performances
        
        # Prepare data for charts
        context['performance_data'] = json.dumps([{
            'month': f"{p.month}/{str(p.year)[-2:]}",
            'person_days': p.total_person_days,
            'works_completed': p.works_completed,
            'expenditure': float(p.total_expenditure)
        } for p in performances])
        
        return context

def get_districts(request):
    state_id = request.GET.get('state_id')
    districts = list(District.objects.filter(
        state_id=state_id
    ).order_by('name').values('id', 'name'))
    return JsonResponse(districts, safe=False)

def get_location(request):
    # This would be implemented to get user's location using browser's Geolocation API
    # For now, return a default location (New Delhi)
    return JsonResponse({
        'lat': 28.6139,
        'lon': 77.2090,
        'district': 'New Delhi',
        'state': 'Delhi'
    })
