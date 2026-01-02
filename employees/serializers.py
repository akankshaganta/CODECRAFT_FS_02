from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
        
    def validate_phone(self, value):
        if not value.isdigit():
            return serializers.ValidationError("phone number must include digits only")
        if len(value)!=10:
            return serializers.ValidationError("phone number should be lenght of 10 digits only")
        return value
    
    def validate_salary(self, value):
        if value<0:
            return serializers.ValidationError("salary should not be negative")
        return value