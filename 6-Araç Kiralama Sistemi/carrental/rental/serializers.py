from rest_framework import serializers
from .models import Car, Rental, User, City, Branch
import math

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password', 'phone_number']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ['id', 'brand', 'model', 'segment', 'fuel', 'gear', 'daily_price', 'branch', 'image'] 

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['id', 'city', 'branch_name']

class RentalSerializer(serializers.ModelSerializer):
    car_brand = serializers.ReadOnlyField(source='car.brand')
    car_model = serializers.ReadOnlyField(source='car.model')
    car_daily_price = serializers.ReadOnlyField(source='car.daily_price')
    user_email = serializers.ReadOnlyField(source='user.email')
    user_first_name = serializers.ReadOnlyField(source='user.first_name')
    user_last_name = serializers.ReadOnlyField(source='user.last_name')
    branch_name = serializers.ReadOnlyField(source='branch.branch_name')

    class Meta:
        model = Rental
        fields = [
            'id', 'user', 'user_email', 'user_first_name', 'user_last_name',
            'car', 'car_brand', 'car_model', 'car_daily_price',
            'branch', 'branch_name', 'start_datetime', 'end_datetime', 
            'total_price', 'status', 'rejection_reason'
        ]
        read_only_fields = ['user', 'total_price']

    def create(self, validated_data):
        start = validated_data['start_datetime']
        end = validated_data['end_datetime']
        car = validated_data['car']

        total_seconds = (end - start).total_seconds()
        days = math.ceil(total_seconds / 86400)
        if days < 1:
            days = 1

        validated_data['total_price'] = days * car.daily_price
        return super().create(validated_data)
# fields karşısına yazacağımız alanlar kullanıcıya gösterilecek alanlar olmalıdır.
# fields karşısına güvenlik açığı oluşturacak veya sistemin arka planında yönetilecek değerler yazılmamalıdır.