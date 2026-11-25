from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet, ViewSet
from .models import User, Car, City, Branch, Rental
from .serializers import UserSerializer, CarSerializer, CitySerializer, BranchSerializer, RentalSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, BasePermission, IsAuthenticated, IsAdminUser
from rest_framework.views import APIView
from rest_framework.status import HTTP_201_CREATED, HTTP_400_BAD_REQUEST
from rest_framework import serializers 
from django_filters.rest_framework import DjangoFilterBackend

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTP_201_CREATED)
        print("Serializer Hataları:", serializer.errors)
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

class IsStaffUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)

class RentalViewSet(viewsets.ViewSet):
    def get_permissions(self):
        if self.action in ['update', 'partial_update']:
            return [IsStaffUser()]
        return [IsAuthenticated()]

    def list(self, request):
        if request.user.is_staff:
            queryset = Rental.objects.all().order_by('-id')
        else:
            queryset = Rental.objects.filter(user=request.user).order_by('-id')
        
        serializer = RentalSerializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = RentalSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

    def update(self, request, pk=None):
        try:
            rental = Rental.objects.get(pk=pk)
        except Rental.DoesNotExist:
            return Response({'error': 'Rezervasyon bulunamadı.'}, status=404)

        new_status = request.data.get('status')
        rejection_reason = request.data.get('rejection_reason', '')

        if new_status in ['approved', 'rejected', 'pending']:
            rental.status = new_status
            rental.staff = request.user
            if new_status == 'rejected':
                rental.rejection_reason = rejection_reason
            
            if new_status == 'approved':
                rental.car.status = 'rented'
                rental.car.save()
            elif new_status == 'rejected':
                rental.car.status = 'available'
                rental.car.save()

            rental.save()
            serializer = RentalSerializer(rental)
            return Response(serializer.data)
        
        return Response({'error': 'Geçersiz durum değeri.'}, status=400)

    def partial_update(self, request, pk=None):
        return self.update(request, pk)

class CarViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['brand', 'segment', 'fuel', 'gear']

class CityViewSet(ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    permission_classes = [AllowAny]

class BranchViewSet(ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['city']

class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'id': request.user.id,
            'email': request.user.email,
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'is_staff': request.user.is_staff
        })    

# ModelViewSet → CRUD hazır gelir, Yazmamıza gerek kalmaz(hazır yapı, az kod)
# ViewSet      → İskelet gelir, metodları kendimiz yazarız(kontrolleri kendimiz sağlarız)

# self --> Sınıfla ilgili bir şeye erişmek istediğimizde kullanılan parametredir
# request --> Gelen HTTP isteği ile ilgiliyse kullanılan parametredir

# Django'nun kendisine ait filtreleme yapısı olmadığı için Django-Filter paketini projeye dahil ettik
# Django-Filter paketi sayesinde URL'deki parametrelere göre filtreleme işlemleri otomatik olarak gerçekleşiyor