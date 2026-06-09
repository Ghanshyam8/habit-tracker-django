from django.urls import path
from .import views
urlpatterns = [
    path('dash/', views.dashboard_page, name='dash'),
    path('complete/<int:id>/', views.complete_habit, name='complete_habit'),
    path('delete/<int:id>', views.delete_habit, name='delete_habit')

]
