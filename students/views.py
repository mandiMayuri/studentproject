from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Student, Course

@login_required

def home(request):
    search = request.GET.get('search')
    if search:
        students = Student.objects.filter(name__icontains=search)
    else:
        students = Student.objects.all()
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    return render(request, 'home.html', {
        'students': students,
        'total_students': total_students,
        'total_courses': total_courses
    })

def add_student(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            course_id=request.POST['course']
        )
        return redirect('/')
    return render(request, 'add.html', {'courses': courses})
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')
def edit_student(request, id):
    student = Student.objects.get(id=id)
    courses = Course.objects.all()
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.phone = request.POST['phone']
        student.course_id = request.POST['course']
        student.save()
        return redirect('/')
    return render(request, 'edit.html', {'student': student, 'courses': courses})
def login_view(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'login.html', {'error': 'Wrong username or password'})
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('/login/')
@login_required
def add_course(request):
    if request.method == 'POST':
        Course.objects.create(
            course_name=request.POST['course_name'],
            fees=request.POST['fees'],
            duration=request.POST['duration']
        )
        return redirect('/')

    return render(request, 'add_course.html')
