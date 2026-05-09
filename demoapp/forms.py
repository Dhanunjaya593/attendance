from django import forms 
from .models import Attendence,Employee


class Add_attendance(forms.ModelForm):
    employee = forms.ModelChoiceField(
        queryset= Employee.objects.all(),
        widget= forms.Select(attrs = {'id':'id_employee','style':'width:300px'}),
        empty_label="Select Employee"
    )
    class Meta:
        model = Attendence 
        fields = "__all__"
