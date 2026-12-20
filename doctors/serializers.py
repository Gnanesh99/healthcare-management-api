
from rest_framework import serializers
from .models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']

    def validate(self, data):
        email = data.get('email', self.instance.email if self.instance else None)
        user = self.context['request'].user

        doctors = Doctor.objects.filter(
            user=user,
            email__iexact=email
        )

        if self.instance:
            doctors = doctors.exclude(id=self.instance.id)

        if doctors.exists():
            raise serializers.ValidationError(
                "A doctor with this email already exists."
            )

        return data
