from django.shortcuts import render
from testapp.forms import StudentForm

def student_input_view(request):
    submitted=False
    sname=''
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            sname=form.cleaned_data['name']
            submitted=True
    form=StudentForm()
    d1={'form':form,'submitted':submitted,'sname':sname}
    return render(request,'testapp/index.html',d1)