from rest_framework import serializers
from .models import Advocate

class AdvocateSerializer(serializers.ModelSerializer):
    position_display = serializers.CharField(source='get_position_display', read_only=True)
    
    class Meta:
        model = Advocate
        fields = ['id', 'name', 'position', 'position_display', 'experience', 'successful_rate', 'rating']
        read_only_fields = ['id']
    
    def validate_name(self, value):
        """Validate name is not empty and has valid length"""
        if not value or len(value.strip()) == 0:
            raise serializers.ValidationError("Name cannot be empty")
        if len(value) > 100:
            raise serializers.ValidationError("Name cannot exceed 100 characters")
        return value
    
    def validate_experience(self, value):
        """Validate experience is non-negative"""
        if value < 0:
            raise serializers.ValidationError("Experience cannot be negative")
        if value > 70:
            raise serializers.ValidationError("Experience cannot exceed 70 years")
        return value
    
    def validate_successful_rate(self, value):
        """Validate successful rate is between 0 and 100"""
        if value < 0 or value > 100:
            raise serializers.ValidationError("Successful rate must be between 0 and 100")
        return value
    
    def validate_rating(self, value):
        """Validate rating is between 0 and 5"""
        if value < 0 or value > 5:
            raise serializers.ValidationError("Rating must be between 0 and 5")
        return value
