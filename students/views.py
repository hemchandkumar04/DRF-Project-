from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def students(request):
    students = [
        {'name':'hemchand','job':'developer','age':24},
        {'name':'prasath','job':'designer','age':26},
        {
        'name':'mani','job':'business man','age':28}
    ]
    return HttpResponse(students)