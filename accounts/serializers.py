from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['id','first_name','last_name','email','password']
    
    def create(self, validated_data):
        user=User.objects.create_user(username=validated_data['email'],**validated_data)
        return user
    