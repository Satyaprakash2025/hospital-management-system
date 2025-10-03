from django.shortcuts import render,redirect
from app1.forms import DoctorForm,PatientForm,AppointmentForm
from app1.models import Doctor,Patient,Appointment
from django.urls import reverse

def doctoradd(request):
    mesg=''
    if request.method=='POST':
        d=DoctorForm(request.POST)
        if d.is_valid():
            d.save()
            mesg="Doctor Details Added"
    form=DoctorForm()
    return render(request,"adddoctor_temp.html",context={'form':form,'mesg':mesg})

def listdoctors(request):
    qs=Doctor.objects.all()
    return render(request,"listdoctors_temp.html",context={'qs':qs})

def home(request):
    return render(request,"base.html")

def doctoredit(request,name):
    d=Doctor.objects.get(name=name)
    if request.method=='POST':
        form=DoctorForm(request.POST,instance=d)
        if form.is_valid():
            form.save()
            return redirect('doctorlist')
    form=DoctorForm(instance=d)
    return render(request,"editdoctor_temp.html",context={'form':form})

def doctordelete(request,name):
    qs=Doctor.objects.filter(name=name)
    qs.delete()
    return redirect('doctorlist')

def patientadd(request):
    msg=""
    if request.method=='POST':
        form=PatientForm(request.POST)
        if form.is_valid():
            form.save()
            msg="Patient Details Saved"
    form=PatientForm()
    return render(request,"patientadd_temp.html",context={'form':form,'msg':msg})

def patientlist(request):
    qs=Patient.objects.all()
    return render(request,"listpatient_temp.html",context={'qs':qs})

def patientedit(request,name):
    d=Patient.objects.get(name=name)
    if request.method=='POST':
        form=PatientForm(request.POST,instance=d)
        if form.is_valid():
            form.save()
            return redirect('patientlist')
        
    form=PatientForm(instance=d)
    return render(request,"editpatient_temp.html",context={'form':form})

def patientdelete(request,name):
    p=Patient.objects.get(name=name)
    p.delete()
    return redirect('patientlist')

def appointment(request):
    msg=""
    if request.method=="POST":
        d=Doctor.objects.get(name=request.POST.get('doctor'))
        p=Patient.objects.get(name=request.POST.get('patient'))
        date=request.POST.get('date')
        time=request.POST.get('time')
        desc=request.POST.get('desc')
        Appointment.objects.create(doctor=d,patient=p,date=date,time=time,description=desc)
        
        
        msg="Appointment is Confirmed"
    qs1=Doctor.objects.all()
    qs2=Patient.objects.all()
    return render(request, "appointment_temp.html", {'qs1': qs1, 'qs2': qs2, 'msg': msg})

def applist(request):
    qs=Appointment.objects.all()
    return render(request,"applist_temp.html",context={'qs':qs})

