from django.urls import path
from . import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('', views.index, name='index'),
    path('dietlogs/', views.ListDietLogs.as_view(), name='dietlogs'),
    path('items/', views.ListItems.as_view(), name='items'),
    path('item/<int:pk>/', views.DetailsItem.as_view()),
    path('authuser/', views.ListAuthUsers.as_view()),
    path('authuser/<int:pk>/', views.DetailsAuthUser.as_view()),
    path('login/', views.LoginView.as_view()),
    path('auth/', views.AuthView.as_view()),
    path('logout/', views.LogoutView.as_view())
]
urlpatterns = format_suffix_patterns(urlpatterns)