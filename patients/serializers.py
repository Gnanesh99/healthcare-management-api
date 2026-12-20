from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']
    def validate(self, data):
        name = data.get('name', self.instance.name if self.instance else None)
        phone = data.get('phone', self.instance.phone if self.instance else None)

        user = self.context['request'].user

        patients = Patient.objects.filter(
            user=user,
            name__iexact=name,
            phone=phone
        )

        if self.instance:
            patients = patients.exclude(id=self.instance.id)

        if patients.exists():
            raise serializers.ValidationError(
                "A patient with this name and phone number already exists."
            )

        return data
