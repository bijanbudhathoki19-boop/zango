from django.shortcuts import render , get_object_or_404, redirect
from .models import Student
from .forms import StudentForm

# Create your views here.


def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students,
        'count': students.count(),
    }
    return render(request, 'firstapp/student_list.html', context)

def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    context = {
        'student': student,
    }
    return render(request, 'firstapp/student_detail.html' , context)


def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            
            return redirect('student_list')
    else:
        form = StudentForm()
    context = {
        'form': form,
        'title': 'Add New Student',
    }
    return render(request, 'firstapp/student_add.html', context)