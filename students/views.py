from django.shortcuts import render
from .models import Student
# Create your views here.
def studentView(request):
    Students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': Students})