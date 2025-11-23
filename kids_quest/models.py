from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class CustomUser(AbstractUser):
    pass

    
class Event(models.Model):
    name = models.CharField(_("Название"), max_length=255)
    guests = models.IntegerField(_("Количество гостей"),null=True)
    budget = models.DecimalField(_("Бюджет"),max_digits=10, decimal_places=2)
    description = models.TextField(_("Описание"),)
    date = models.DateField(_("Дата"),)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Праздник")
        verbose_name_plural = _("Проздники")
    
class Team(models.Model):
    name = models.CharField(_("Название"),max_length=100)
    budget = models.DecimalField(_("Бюджет"),max_digits=10, decimal_places=2)
    room = models.CharField(max_length=20)
    description = models.TextField(_("Описание"),)
    events = models.ForeignKey(Event, on_delete=models.CASCADE, null=True)
    
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Команда")
        verbose_name_plural = _("Команды")
    
class Employee(models.Model):
    name = models.CharField(_("Имя"),max_length=100)
    age = models.IntegerField(_("Возраст"),)
    position = models.CharField(_("Должность"),max_length=100)
    salary = models.DecimalField(_("Зарплата"),max_digits=10, decimal_places=2)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, null=True)
    

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Сотрудник")
        verbose_name_plural = _("Сотрудники")
    
class Client(models.Model):
    name = models.CharField(_("Имя"),max_length=100)
    date_of_birth = models.DateField(_("Дата рождения"),)
    phone_number = models.IntegerField(_("Номер телефона"),)
    email = models.EmailField()
    discount = models.IntegerField(_("Процент скидки"),)
    town = models.CharField(_("Город"),max_length=100)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Клиент")
        verbose_name_plural = _("Клиенты")
    