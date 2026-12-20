
from rest_framework import serializers
from .models import PatientDoctorMapping

class MappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientDoctorMapping
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']

    def validate(self, data):
        patient = data['patient']
        doctor = data['doctor']
        user = self.context['request'].user

        if patient.user != user:
            raise serializers.ValidationError("Invalid patient.")

        if doctor.user != user:
            raise serializers.ValidationError("Invalid doctor.")

        return data
