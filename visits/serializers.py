from rest_framework import serializers
from .models import Worker, Unit, Visit


class UnitListSerializer(serializers.ModelSerializer):
    """Serializer for listing units."""
    
    class Meta:
        model = Unit
        fields = ['id', 'name']


class VisitCreateSerializer(serializers.Serializer):
    """Serializer for creating a visit."""
    unit_pk = serializers.IntegerField()
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()

    def validate_unit_pk(self, value):
        """Validate that the unit exists."""
        if not Unit.objects.filter(pk=value).exists():
            raise serializers.ValidationError("Unit does not exist.")
        return value


class VisitResponseSerializer(serializers.ModelSerializer):
    """Serializer for visit response."""
    visit_pk = serializers.IntegerField(source='id', read_only=True)
    
    class Meta:
        model = Visit
        fields = ['visit_pk', 'datetime']
