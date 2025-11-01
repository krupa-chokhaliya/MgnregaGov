from django.db import models

class State(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=2, unique=True)
    
    def __str__(self):
        return self.name

class District(models.Model):
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=5, unique=True)
    
    def __str__(self):
        return f"{self.name}, {self.state.name}"

class MGNREGAPerformance(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    year = models.PositiveIntegerField()
    month = models.PositiveIntegerField()
    
    # Performance metrics
    total_job_cards = models.PositiveIntegerField(default=0)
    total_households_worked = models.PositiveIntegerField(default=0)
    total_person_days = models.PositiveIntegerField(default=0)
    sc_workforce = models.PositiveIntegerField(default=0)
    st_workforce = models.PositiveIntegerField(default=0)
    women_workforce = models.PositiveIntegerField(default=0)
    total_works_taken = models.PositiveIntegerField(default=0)
    works_completed = models.PositiveIntegerField(default=0)
    works_in_progress = models.PositiveIntegerField(default=0)
    
    # Financial data
    total_funds_received = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_expenditure = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    class Meta:
        unique_together = ('district', 'year', 'month')
        ordering = ['-year', '-month']
    
    def __str__(self):
        return f"{self.district.name} - {self.month}/{self.year}"
