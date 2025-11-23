from django.contrib import admin
from .models import Employee, Team, Client, CustomUser, Event

admin.site.register(Employee)
admin.site.register(Team)
admin.site.register(Client)
admin.site.register(CustomUser)
admin.site.register(Event)