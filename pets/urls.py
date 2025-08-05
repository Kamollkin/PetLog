from django.urls import path
from .views import RegisterView, UserListView, PetListCreateView, PetRetrieveUpdateDestroyView


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('pets/', PetListCreateView.as_view(), name = 'pet-list-create'),
    path('pets/<int:pk>/', PetRetrieveUpdateDestroyView.as_view(), name = 'pet-detail'),
    path('users/', UserListView.as_view(), name='user-list'),
]