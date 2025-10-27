from rest_framework import serializers
from .models import Category
from users.models import User

class CategorySerializer(serializers.ModelSerializer):
    artisans = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at', 'artisans']
