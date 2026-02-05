from django.db import models
from django import forms

class PasswordField(forms.CharField):
    widget = forms.PasswordInput

class PasswordModelField(models.CharField):
    def formfield(self, **kwargs):
        defaults = {'form_class': PasswordField}
        defaults.update(kwargs)
        return super().formfield(**defaults)

class TestUser(models.Model):
    username = models.CharField(max_length=50)
    password = PasswordModelField(max_length=100)

    def __str__(self):
        return self.username