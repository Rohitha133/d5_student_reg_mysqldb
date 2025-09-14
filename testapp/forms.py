from django import forms
from testapp.models import Stu_Reg

class StudentForm(forms.ModelForm):
    name=forms.CharField()
    rollno=forms.IntegerField()
    marks=forms.IntegerField()
    class Meta:
        model=Stu_Reg
        fields='__all__'