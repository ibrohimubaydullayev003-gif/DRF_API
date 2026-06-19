from django.urls import path
from .views import *

urlpatterns = [
    path('hello/', hello_api),
    path('students/', students_api),
    path('name/', name_api),
    path('age/', age_api),
    path('courses/', courses_api),
    path('citi/', citi_api),
]