from django.db.models import Q
from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, DetailView
from .models import Student
from .forms import StudentForm


def about(request):
    return render(request, 'about.html')


def student_home(request):
    return render(request, 'student_home.html')


def contact(request):
    return render(request, 'contact.html')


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
    paginate_by = 5

    SORT_MAP = {
        'name': ['lastname', 'firstname'],
        'id': ['id'],
        'date': ['created_at'],
    }

    def get_sort_params(self):
        sort_by = self.request.GET.get('sort', 'name')
        if sort_by not in self.SORT_MAP:
            sort_by = 'name'

        default_dir = 'desc' if sort_by == 'date' else 'asc'
        direction = self.request.GET.get('dir', default_dir)
        if direction not in ('asc', 'desc'):
            direction = default_dir

        return sort_by, direction

    def get_search_query(self):
        return self.request.GET.get('q', '').strip()

    def get_queryset(self):
        sort_by, direction = self.get_sort_params()
        search_query = self.get_search_query()

        queryset = Student.objects.all()

        if search_query:
            filters = (
                Q(firstname__icontains=search_query)
                | Q(lastname__icontains=search_query)
                | Q(course__icontains=search_query)
            )
            if search_query.lstrip('#').isdigit():
                filters |= Q(id=int(search_query.lstrip('#')))
            queryset = queryset.filter(filters)

        fields = self.SORT_MAP[sort_by]
        if direction == 'desc':
            order_fields = [f'-{field}' for field in fields]
        else:
            order_fields = fields

        return queryset.order_by(*order_fields)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        sort_by, direction = self.get_sort_params()
        search_query = self.get_search_query()
        context['total_students'] = context['paginator'].count
        context['current_sort'] = sort_by
        context['current_dir'] = direction
        context['search_query'] = search_query
        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'