from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, DetailView
from .models import Student
from .forms import StudentForm


def students(request):
    return render(request, 'student_home.html')


def about(request):
    return render(request, 'about.html')


def student_home(request):
    return render(request, 'student_home.html')


def contact(request):
    return render(request, 'contact.html')


def students(request):
    student_list = Student.objects.all()
    return render(
        request,
        'student_home.html',
        {'students': student_list}
    )


def students(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            Student.objects.create(
                firstname=form.cleaned_data["firstname"],
                lastname=form.cleaned_data["lastname"],
                course=form.cleaned_data["course"],
                age=form.cleaned_data["age"],
            )
            print(form.cleaned_data)
    else:
        form = StudentForm()

    return render(request, "student_home.html", {"form": form})


class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    ordering = ['lastname', 'firstname']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

# Create your views here.