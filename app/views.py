from django.shortcuts import render,HttpResponse,redirect
from .admin import Table

# Create your views here.
# def index(request):
#     return HttpResponse('hy this for testing ')
def index(request):
    return render(request,'index.html')

def show(request):
    return render(request,'show.html')

def table(request):
    data = Table.objects.all()
    context= {'data':data}
    return render(request,'table.html',context)

def update(request,pk):
    obj=Table.objects.get(id=pk)
    if request.method=="POST":
        roll=request.POST.get('roll')
        name=request.POST.get('name')
        subject=request.POST.get('sub')
        marks=request.POST.get('marks')

        obj.name=name
        obj.roll=roll
        obj.sub=subject
        obj.marks=marks
        obj.save()
        return redirect('table')
    det={'obj':obj}
    return render(request,'update.html',det)

def create(request):
    if request.method =="POST":
        roll=request.POST['roll']
        name=request.POST['name']
        sub=request.POST['sub']
        marks=request.POST['marks']
        
        detail=Table(roll=roll,name=name,sub=sub,marks=marks)
        detail.save()
        return redirect('table')
    return render(request,'create.html')


def delete(request,pk):
    obj=Table.objects.get(id=pk)
    obj.delete()
    data = Table.objects.all()
    context= {'data':data}
    return render(request,'table.html',context)
    
