from django.contrib import admin
from .models import State, District, MGNREGAPerformance

class DistrictInline(admin.TabularInline):
    model = District
    extra = 1

@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')
    inlines = [DistrictInline]

@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('name', 'state', 'code')
    list_filter = ('state',)
    search_fields = ('name', 'code')
    list_select_related = ('state',)

@admin.register(MGNREGAPerformance)
class MGNREGAPerformanceAdmin(admin.ModelAdmin):
    list_display = ('district', 'year', 'month', 'total_person_days', 'works_completed')
    list_filter = ('district__state', 'year', 'month')
    search_fields = ('district__name', 'district__state__name')
    list_select_related = ('district', 'district__state')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('district', 'year', 'month')
        }),
        ('Workforce Data', {
            'fields': (
                'total_job_cards',
                'total_households_worked',
                'total_person_days',
                'sc_workforce',
                'st_workforce',
                'women_workforce'
            )
        }),
        ('Works Information', {
            'fields': (
                'total_works_taken',
                'works_completed',
                'works_in_progress'
            )
        }),
        ('Financial Data', {
            'fields': (
                'total_funds_received',
                'total_expenditure'
            )
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('district__state')
