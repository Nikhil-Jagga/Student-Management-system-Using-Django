from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# SHOW ALL STUDENTS
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


# ADD STUDENT
def student_form(request):
    if request.method == "POST":
        Student.objects.create(
            roll=request.POST['roll'],
            name=request.POST['name'],
            class_name=request.POST['class'],
            age=request.POST['age'],
            contact=request.POST['contact']
        )
        return redirect('student_list')

    return render(request, 'student_form.html')


# UPDATE STUDENT
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.roll = request.POST['roll']
        student.name = request.POST['name']
        student.class_name = request.POST['class']
        student.age = request.POST['age']
        student.contact = request.POST['contact']
        student.save()
        return redirect('student_list')

    return render(request, 'student_update.html', {'student': student})


# DELETE STUDENT
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

