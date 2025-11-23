from django import forms
from .models import Client
from .models import Team
from .models import Event


        
class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'date_of_birth', 'phone_number', 'email', 'discount', 'town']
        
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'guests', 'budget', 'description', 'date']
        
class TeamEventForm(forms.Form):
    team = forms.ModelChoiceField(
        queryset=Team.objects.all(),
        label="Выберите команду"
    )
    event = forms.ModelChoiceField(
        queryset=Event.objects.all(),
        label="Выберите мероприятие"
    )
        
