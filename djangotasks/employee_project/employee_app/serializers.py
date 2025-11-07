from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'name', 'email', 'photo']

    def validate_photo(self, photo):
        max_size = 5 * 1024 * 1024  
        if photo and photo.size > max_size:
            raise serializers.ValidationError("Image size cannot exceed 5 MB")
        return photo
