from rest_framework import serializers
from .models import DietLog, Item, AuthUser

class DietLogSerializer(serializers.ModelSerializer):
    mealtime = serializers.DateTimeField(
        format='%Y-%m-%d %H:%M:%S',
        input_formats=['iso-8601', '%Y-%m-%d %H:%M:%S'],
        required=False)

    class Meta:
        model = DietLog
        fields = '__all__'

class ItemSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True, format='%Y-%m-%d %H:%M:%S')
    due_date = serializers.DateTimeField(format='%Y-%m-%d', input_formats=['iso-8601', '%Y-%m-%d %H:%M:%S'], required=False)

    class Meta:
        model = Item
        fields = '__all__'

class AuthUserSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    def create(self, validated_data, *args, **kwargs):
        validated_data['is_active'] = True
        password = validated_data.pop('password1')
        validated_data.pop('password2')
        instance = super().create(validated_data, *args, **kwargs)
        instance.set_password(password)
        instance.save()
        return instance

    class Meta:
        model = AuthUser
        exclude = ['password']
