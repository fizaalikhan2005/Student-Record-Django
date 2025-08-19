from django.shortcuts import redirect, render
from .models import Student
# Create your views here.
def home(request):
    students = Student.objects.all()
    context = {
        'student': students
    }
    return render(request, 'index.html', context)

def form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        subject = request.POST.get('subject')
        marks = request.POST.get('marks')
        Student.objects.create(name=name, roll_no=roll_no, subject=subject, marks=marks )
        return redirect('home')
    
def search(request):
    query = request.GET.get('roll')
    students = Student.objects.all()
    if query:
        students = Student.objects.filter(roll_no__icontains=query)
    context = {
        'student': students
    }
    return render(request, 'index.html', context)