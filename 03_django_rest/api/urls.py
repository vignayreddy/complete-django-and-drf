from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('employees',views.EmployeeViewset,basename='employee')


urlpatterns = [

    path('students/',views.studentsView), # GET and POST
    path('students/<int:pk>/',views.studentDetailView), # GET,PUT and DELETE


    # # Class based views URLS
    # path('employees/',views.Employees.as_view()),
    # path('employees/<int:pk>/',views.EmployeeDetail.as_view()),

    path('',include(router.urls))
    

]