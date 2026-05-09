from django.shortcuts import render,redirect
from .models import Attendence
from .forms import Add_attendance 
import pandas as pd
from django.http import HttpResponse
# Create your views here. 

def home(request):
    search = request.GET.get('name','').strip()
    post = Attendence.objects.all() 

    print("SEARCH = ",search)
    if(search):
        post = post.filter(employee__name__icontains = search) 
    print("Result_count", post.count())
    context ={
        'post':post
    }

    return render(request,'base.html',context)
def create_list(request):
    if(request.method == "POST"):
        add_list = Add_attendance(request.POST)
        if(add_list.is_valid()):
            add_list.save()
            return redirect('/')
    else:
        add_list = Add_attendance()
    return render(request,'demo.html',{'add_list':add_list})


def export_excel(request):
    data = Attendence.objects.all().values(
        'employee__employeeId',
        'employee__name',
        'employee__department',
        'sites',
        'date',
        'attendence_value'
    ) 

    df = pd.DataFrame(list(data)) 

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; fillname= attandance.xlsx' 

    df.to_excel(response,index=False) 

    return response
