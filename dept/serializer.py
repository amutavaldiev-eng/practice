from rest_framework import serializers
from .models import *


        
class DeptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dept
        fields = '__all__'
        read_only_fields = ['due_date','shop','created_at','paid_at']
        
    def validate_amount(self,data):
        if data <= 0:
            raise serializers.ValidationError("Amount must be greter than 0")
        return data
