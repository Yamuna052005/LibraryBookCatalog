from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Book
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fields='__all__'
        read_only_fields=['id','created_at']
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model =User
        fields = ['id','username','email','password']
        extra_kwargs = {'password':{'write_only':True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)     