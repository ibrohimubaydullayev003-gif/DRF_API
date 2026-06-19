from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def hello_api(request):
    return Response({"message": "Hello DRF"})



@api_view(['GET'])
def students_api(request):
    students = [
        {"id": 1, "name": "Ali"},
        {"id": 2, "name": "Vali"},
        {"id": 3, "name": "Hasan"},
    ]
    return Response(students)



@api_view(['POST'])
def name_api(request):
    name = request.data.get("name")
    return Response({"name": name})



@api_view(['POST'])
def age_api(request):
    age = request.data.get('age')
    return Response({'age': age})



@api_view(['GET'])
def courses_api(request):
    courses = ["Python", "Django", "DRF"]
    return Response(courses)


@api_view(['POST'])
def citi_api(request):
    citi = request.data.get("citi")
    return Response({"status": citi})