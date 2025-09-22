from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import generics
from .serializers import *

from django.middleware.csrf import get_token
from django.http import JsonResponse
from django.contrib.auth import authenticate, login as auth_login, logout
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authentication import BasicAuthentication


# Create your views here.
def index(request):
    return HttpResponse('Hello world, agin')

class ListDietLogs(generics.ListCreateAPIView):
    queryset = DietLog.objects.all()
    serializer_class = DietLogSerializer

class ListItems(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Item.objects.all()
    serializer_class = ItemSerializer

class DetailsItem(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


class LoginView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request, format=None):
        print('post')
        username = request.data.get('username')
        password = request.data.get('password')
        print(username, password)
        user = authenticate(request, username=username, password=password)
        print(username, password)
        print(user)
        if user is not None:
            auth_login(request, user)
            s = AuthUserSerializer(user)
            response = JsonResponse({
                'success': True,
                'sessionid': request.session.session_key,
                'csrftoken': get_token(request),
                'data': s.data}, status=200)
            return response
        else:
            return JsonResponse({'success': False}, status=430)

class ListAuthUsers(generics.ListCreateAPIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    queryset = AuthUser.objects.all()
    serializer_class = AuthUserSerializer


class DetailsAuthUser(generics.RetrieveUpdateDestroyAPIView):
    queryset = AuthUser.objects.all()
    serializer_class = AuthUserSerializer

class LogoutView(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [AllowAny]

    def post(self, request):
        logout(request)
        return Response({'success': True})

class AuthView(APIView):
    #BasicAuthentication 일때는 session 동작을 안한다.
    #authentication_classes = [BasicAuthentication]
    permission_classes = [AllowAny]

    def get(self, request, format=None):
        user = self.request.user
        print(user)
        if user.is_authenticated:
            context = {'format': None, 'request': self.request}
            serializer = AuthUserSerializer(AuthUser.objects.get(pk=user.pk), context=context)
            return JsonResponse(serializer.data, status=200)
        else:
            serializer = AuthUserSerializer(user)
            return JsonResponse(serializer.data, status=401) #Unauthorized


class LogoutView(APIView):
    #authentication_classes = [BasicAuthentication]
    #permission_classes = [AllowAny]

    def post(self, request):
        logout(request)
        return Response({'success': True})

