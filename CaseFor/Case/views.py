from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView
from .utils import MyMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout

from .models import Case, Category
from .forms import CaseForm, UserRegisterForm, UserLoginForm


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Регистрация прошла успешно')
            user = form.save()
            login(request, user)
        else:
            messages.error(request, 'Ошибка регистрации')
    else:
        form = UserRegisterForm()
    return render(request, 'Case/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('Home')
    else:
        form = UserLoginForm
    return render(request, 'Case/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('Login')

class HomeCase(ListView, MyMixin):
    model = Case
    context_object_name = 'case'
    template_name = 'Case/home_case_list.html'
    extra_context = {'title':'Главная'}
    paginate_by = 3

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title']= 'Главная страница'
        return context

    def get_queryset(self):
        return Case.objects.filter(is_published=True).select_related('category')


class CaseByCategory(ListView):
    model = Case
    template_name = 'Case/home_case_list.html'
    context_object_name = 'case'
    allow_empty = False
    paginate_by = 3

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title']= Category.objects.get(pk=self.kwargs['category_id'])
        return context

    def get_queryset(self):
        return Case.objects.filter(category_id=self.kwargs['category_id'], is_published=True).select_related('category')


class ViewCase(DetailView):
    model = Case
    context_object_name = 'case_item'


# class AddCase(CreateView):
#     form_class = CaseForm
#     template_name = 'Case/add_case.html'
#     login_url = '/admin/'


# def test(request):
#     objects = ['john', 'paul', 'george', 'ringo', 'john2', 'paul2', 'george2', 'ringo2']
#     paginator = Paginator(object, 2)
#     page_num = request.GET.get('page', 1)
#     page_objects = paginator.get_page(page_num)
#     return render(request, 'Case/test.html', {'page_obj': page_objects})

# def test(request):
#     objects = ['john', 'paul', 'george', 'ringo', 'john2', 'paul2', 'george2', 'ringo2']
#     paginator = Paginator(object, 2)
#     page_num = request.GET.get('page', 1)
#     page_objects = paginator.get_page(page_num)
#     return render(request, 'Case/test.html', {'page_obj': page_objects})

# def index(request):
#     case = Case.objects.all()
#     categories = Category.objects.all()
#     context = {
#         'case': case,
#         'title': 'Список записей',
#     }
#     return render(request, 'Case/index.html', context=context)


# def get_category(request, category_id):
#     case = Case.objects.filter(category_id=category_id)
#     categories = Category.objects.all()
#     category = Category.objects.get(pk=category_id)
#     context = {
#         'case': case,
#         'category': category
#     }
#     return render(request, 'Case/category.html' , context=context)


# def view_case(request, case_id):
#     #case_item = Case.objects.get(pk=case_id)
#     case_item = get_object_or_404(Case, pk=case_id)
#     context = {
#         'case_item': case_item
#     }
#     return render(request, 'case/view_case.html', context=context)


def add_case(request):
    if request.method == 'POST':
        form = CaseForm(request.POST)
        if form.is_valid():
            # case = Case.objects.create(**form.cleaned_data)
            case = form.save()
            return redirect('Home')
    else:
        form = CaseForm()
    return render(request, 'Case/add_case.html', {'form': form})


