from django.contrib import admin
from testapp.models import Stu_Reg

class StudentAdmin(admin.ModelAdmin):
    list_display = ['name','rollno','marks']
admin.site.register(Stu_Reg,StudentAdmin)