from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student

def home(request):
    return render(request, 'admission/home.html')

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'admission/add_student.html', {'form': form, 'action':'Add'})

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'admission/add_student.html', {'form': form, 'action':'Edit'})

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'admission/confirm_delete.html', {'student': student})

def student_list(request):
    students = Student.objects.all().order_by('-created_at')
    return render(request, 'admission/student_list.html', {'students': students})

def chatbot(request):
    return render(request, 'admission/chatbot.html')
