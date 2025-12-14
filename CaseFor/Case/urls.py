from django.contrib import admin
from django.urls import path
from django.views.decorators.cache import cache_page

from Case.views import HomeCase, CaseByCategory, ViewCase, add_case, register, user_login, user_logout
# from Case.views import index, get_category, view_case, AddCase, test

urlpatterns = [
    # path('', index, name='Home'),
    # path('category/<int:category_id>', get_category, name='Category'),
    # path('category/<int:category_id>', CaseByCategory.as_view(), name='Category'),
    # path('case/add_case', AddCase.as_view(), name='Add_case'),
    # path('test/', test, name='Test'),
    path('', HomeCase.as_view(), name='Home'),
    path('category/<int:category_id>', CaseByCategory.as_view(), name='Category'),
    path('case/<int:pk>', CaseByCategory.as_view(), name='View_case'),
    path('case/add_case', add_case, name='Add_case'),
    path('register/', register, name='Register'),
    path('login/', user_login, name='Login'),
    path('logout/', user_logout, name='Logout'),
]