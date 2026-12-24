
from django.contrib import admin
from django.urls import path

from students.views import (
    home,
    add_student,
    delete_student,
    edit_student,
    login_view,
    logout_view,
    add_course
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('add/', add_student),
    path('delete/<int:id>/', delete_student),
    path('edit/<int:id>/', edit_student),
    path('login/', login_view),
    path('logout/', logout_view),
    path('course/add/', add_course),
]