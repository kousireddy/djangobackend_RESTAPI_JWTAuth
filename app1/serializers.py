from rest_framework import serializers
from .models import persondetails,marks
from django.contrib.auth.models import User

class persondetailsserializer(serializers.ModelSerializer):
    class Meta:
        model = persondetails
        fields = '__all__'

class marksserializer(serializers.ModelSerializer):
    class Meta:
        model = marks
        fields = '__all__'

class Userserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username','password','email']
    
    def create(self,validate_data):
        user = User.objects.create_user(username=validate_data['username'],password=validate_data['password'],email=validate_data.get('email',''))
        return user