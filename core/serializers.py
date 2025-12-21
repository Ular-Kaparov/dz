from rest_framework import serializers
from .models import CustomUser, Project, Task

class Userserializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 'role', 'password']
        
    def create(self, validated_data):
        user = CustomUser.objects.create_user(**validated_data)
        return user
    
class ProjectSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'owner', 'created_at']


class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'project', 'owner', 'created_at', 'updated_at']