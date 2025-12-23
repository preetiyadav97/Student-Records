from django.shortcuts import render,HttpResponse,redirect
from .admin import Tabledetail




def show(request):
    return render(request,'show.html')

def table(request):
    data = Tabledetail.objects.all()
    context= {'data':data}
    return render(request,'table.html',context)

def update(request,pk):
    obj=Tabledetail.objects.get(id=pk)
    if request.method=="POST":
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        profile=request.POST.get('profile')
        salary=request.POST.get('salary')

        obj.name=name
        obj.phone=phone
        obj.profile=profile
        obj.salary=salary
        obj.save()
        return redirect('table')
    det={'obj':obj}
    return render(request,'update.html',det)

def create(request):
    if request.method =="POST":
        name=request.POST['name']
        phone=request.POST['phone']
        profile=request.POST['profile']
        salary=request.POST['salary']
        
        detail=Tabledetail(phone=phone,name=name,salary=salary,profile=profile)
        detail.save()
        return redirect('table')
    return render(request,'create.html')


def delete(request,pk):
    obj=Tabledetail.objects.get(id=pk)
    obj.delete()
    data = Tabledetail.objects.all()
    context= {'data':data}
    return render(request,'table.html',context)
    
