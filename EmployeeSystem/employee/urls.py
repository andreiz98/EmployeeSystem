from django.urls import path

from employee import views
from employee.views import EmployeeDeleteView

urlpatterns = [
    path('create_employee/', views.EmployeeCreateView.as_view(), name='create-employee'),
    path('list_employees/', views.EmployeeListView.as_view(), name='list-employees'),
    path('update_employee/<int:pk>/', views.EmployeeUpdateView.as_view(), name='update-employee'),
    path('delete_employee/<int:pk>/', EmployeeDeleteView.as_view(), name='delete-employee'),
    path('detail_employee/<int:pk>/', views.EmployeeDetailView.as_view(), name='detail-employee'),
]