from django.http import HttpResponse
from django.shortcuts import render
from .models import Employee
from .models import Team
from .models import Client, Event
from .forms import ClientForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import TeamEventForm
from datetime import datetime

@login_required
def home(request):
    return render(request, "home.html")

def logout_now(request):
    return HttpResponse("<h1>Вы вышли из фллфунта</h1>Приходите ещё!")


def employee_info(request):
    return HttpResponse("Здесь будет полезная информация для сотрудников")
    
    

def employee_detail(request, employee_id):
    employee = Employee.objects.get(id=employee_id)
    return render(request, "employee_detail.html", {"employee":employee})
    





def client_create_view(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            print(Client.objects.all())
    else:
        form = ClientForm()
    return render(request, 'client_form.html', {'form':form})


def employee_list(request):
    query = request.GET.get('q')
    employees =Employee.objects.all()
    if query:
        employees = Employee.objects.filter(name__icontains=query)
        
        
    teams = Team.objects.all()
    # Фильтр по команде
    team_filter = request.GET.get('team')
    employees = employees.filter(team__id=team_filter)
    
    return render(request, 'employee_list.html', {'employees': employees, 'teams': teams, 'selected_team':team_filter})

@login_required
def assign_team_event(request):
    if request.method == 'POST':
        form = TeamEventForm(request.POST)
        if form.is_valid():
            team = form.cleaned_data['team']
            event = form.cleaned_data['event']
            team.events = event  # Привязка мероприятия к команде
            team.save()  # Сохранение изменений в базе данных
            return redirect('home')  # Замените 'success' на вашу целевую страницу
    else:
        form = TeamEventForm()
    return render(request, 'assign_team_event.html', {'form': form})



def event_list(request):
    events = Event.objects.all()

    date_query = request.GET.get("date", "")
    
    if date_query:
        parsed_date = datetime.strptime(date_query, "%Y-%m-%d").date()
        events = events.filter(date=parsed_date)

    return render(request, "event_list.html", {"events": events})