from django.shortcuts import render,redirect,get_object_or_404
from .forms import *
from .models import *
from django.contrib import messages


# Create your views here.
ADMIN_MAIL='admin111@gmail.com'
ADMIN_PASSWORD='111'


def index(request):
    return render(request,'index.html')

def login(request):
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')

        #admin login
        if email==ADMIN_MAIL and password==ADMIN_PASSWORD:
            request.session['role']='admin'
            request.session['email']=email
            return redirect(admin_home)
        
        #user login
        obj=Reg_table.objects.filter(email=email,password=password)
        if obj.exists():
            user=obj.first()
            request.session['role']='user'
            request.session['user_id']=user.id
            request.session['email']=user.email
            request.session['name']=user.name
            return redirect(user_home)
        
        else:
             msg='invalid email or password'
        return render(request,'login.html',{'msg':msg})
    
    return render(request,'login.html')


# def register(request):
#     if request.method=='POST':
#         Fname=request.POST.get('name')
#         Place=request.POST.get('place')
#         Phone=request.POST.get('phone')
#         Email=request.POST.get('email')
#         Age=request.POST.get('age')
#         Adress=request.POST.get('address')
#         Password=request.POST.get('password')
        

#         obj = Reg_table.objects.create(name=Fname,place=Place,phone=Phone,email=Email,age=Age,address=Adress,password=Password)
#         obj.save()
#         if obj:
#             return render(request,'login.html')
#         else:
#             return render('register.html')
#     return render(request,'register.html')

def register(request):
    if request.method == 'POST':
        Fname = request.POST.get('name')
        Place = request.POST.get('place')
        Phone = request.POST.get('phone')
        Email = request.POST.get('email')
        Age = request.POST.get('age')
        Adress = request.POST.get('address')
        Password = request.POST.get('password')

        
        if Reg_table.objects.filter(email=Email).exists():
            messages.error(request, "Email already registered. Please login.")
            return redirect(login)

        obj = Reg_table.objects.create(name=Fname,place=Place,phone=Phone,email=Email,age=Age,address=Adress,password=Password)
        obj.save()

        messages.success(request, "Registration successful! Please login.")
        return redirect(login)

    return render(request, 'register.html')


def index_view(request):
    return render(request,'index_view.html')


# def admin_home(request):
#     total_users = Reg_table.objects.count()


#     print("User count:", total_users)  # counts all registered users
    
#     return render(request, 'admin_home.html', {'total_users': total_users})

def admin_home(request):
    total_users = Reg_table.objects.count()
    total_doctors = Doctor.objects.count()
    total_appointments = Appointment.objects.count()
    # total_reports = Report.objects.count()

    
    print("User count:", total_users)
    print("Doctor count:", total_doctors)
    print("Appointment count:", total_appointments)
    # print("Report count:", total_reports)

    return render(request, 'admin_home.html', {
        'total_users': total_users,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        # 'total_reports': total_reports,
    })



def user_home(request):
    if 'user_id' not in request.session:
        return redirect(login)
    user_id = request.session['user_id']
    user = Reg_table.objects.get(id=user_id)

    appnt = Appointment.objects.filter(patient_id=user_id).order_by('-date')[:5]
    return render(request, 'user_home.html',{'user': user,'appnt':appnt})



# def doctor_home(request):
#     if 'doctor_id' not in request.session:
#         return redirect('doctor_login')

#     doctor = Doctor.objects.get(id=request.session['doctor_id'])
#     return render(request, 'doctor_home.html', {'doctor': doctor})



def manage_users(request):
    users = Reg_table.objects.all()
    return render(request, "manage_users.html", {"users": users})


# def add_doctor(request):
#     if request.method == "POST":
#         form = DoctorForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('manage_doctor')   
#     else:
#         form = DoctorForm()  

#     return render(request, 'add_doctor.html', {'form': form})


def add_doctor(request):
    # if 'admin_id' not in request.session:  # only admin can add doctor
    #     return redirect('login')

    if request.method == "POST":
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_doctor')  # after adding doctor go to list
    else:
        form = DoctorForm()
    return render(request, 'add_doctor.html', {'form': form})


def manage_doctor(request, specialization=None):
    if specialization:
        doctors = Doctor.objects.filter(specialization__iexact=specialization)
    else:
        doctors = Doctor.objects.all()
    return render(request, 'manage_doctor.html', {'doctors': doctors})




# def book_appointment(request):
#     if 'user_id' not in request.session:   
#         return redirect('login')   

#     if request.method == 'POST':
#         form = AppointmentForm(request.POST)
#         if form.is_valid():
#             appnt = form.save(commit=False)
            
#             appnt.patient_id = request.session['user_id']
#             appnt.save()
#             return redirect('user_appointment')  
#     else:
#         form = AppointmentForm()
    
#     return render(request, 'book_appointment.html', {'form': form})

def book_appointment(request):
    if 'user_id' not in request.session:   
        return redirect('login')   

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appnt = form.save(commit=False)
            appnt.patient = Reg_table.objects.get(id=request.session['user_id'])
            appnt.save()
            return redirect('user_appointment')  
    else:
        form = AppointmentForm()
    
    return render(request, 'book_appointment.html', {'form': form})


def user_appointment(request):
    if 'user_id' not in request.session:
        return redirect(login)
    appnt = Appointment.objects.filter(patient_id=request.session['user_id'])
    return render(request,'user_appointment.html',{'appnt':appnt})

def admin_appointments(request):
    if request.method == "POST":
        app_id = request.POST.get("appointment_id")
        action = request.POST.get("action")
        appointment = get_object_or_404(Appointment, id=app_id)

        if action == "confirm":
            appointment.status = "Confirmed"
        elif action == "cancel":
            appointment.status = "Cancelled"
        appointment.save()
        return redirect("admin_appointments")   

    appnt = Appointment.objects.all().order_by('-date')
    return render(request, 'admin_appointments.html', {'appointments': appnt})


def user_profile(request):
    if 'user_id' not in request.session:   
        return redirect(login)
    
    user_id= request.session['user_id']
    user = get_object_or_404(Reg_table,id=user_id)
    return render(request,'user_profile.html',{'user':user})


def update_profile(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    user_id = request.session['user_id']
    user = get_object_or_404(Reg_table, id=user_id)

    if request.method == "POST":
        user.name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')
        user.password = request.POST.get('password')  
        user.save()
        return redirect('user_profile')

    return render(request, 'update_profile.html', {'user': user})


def user_doctor_list(request):
    if 'user_id' not in request.session:
        return redirect(login)
    
    doct = Doctor.objects.all()
    return render(request,'user_doctor_list.html',{'doct':doct})








#update section


def doctor_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        doctor = Doctor.objects.filter(email=email, password=password).first()

        if doctor:  # if doctor exists
            request.session['doctor_id'] = doctor.id
            return redirect('doctor_home')
        else:
            return render(request, 'doctor_login.html', {'error': 'Invalid Credentials'})

    return render(request, 'doctor_login.html')


from django.shortcuts import render, redirect
from .models import Appointment, Doctor

def doctor_home(request):
    if 'doctor_id' not in request.session:
        return redirect('doctor_login')

    doctor = Doctor.objects.get(id=request.session['doctor_id'])

    # Fetch all appointments for this doctor
    appointments = Appointment.objects.filter(doctor=doctor)

    return render(request, 'doctor_home.html', {'doctor': doctor,
        'appointments': appointments
    })



def doctors_by_specialization(request, specialization):
    doctors = Doctor.objects.filter(specialization__iexact=specialization)
    return render(request, 'user_doctor_list.html', {'doct': doctors, 'specialization': specialization})


from django.shortcuts import redirect

def logout(request):
    return redirect('index')  # redirect to login page
