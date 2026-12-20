
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import PatientDoctorMapping
from .serializers import MappingSerializer
from patients.models import Patient
from doctors.serializers import DoctorSerializer


class MappingListCreateView(generics.ListCreateAPIView):
    serializer_class = MappingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PatientMappingDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        patient = get_object_or_404(
            Patient,
            id=id,
            user=request.user
        )

        mappings = PatientDoctorMapping.objects.filter(
            patient=patient,
            user=request.user
        )

        doctors = [mapping.doctor for mapping in mappings]

        serializer = DoctorSerializer(doctors, many=True)
        return Response(serializer.data)

    def delete(self, request, id):
        mapping = get_object_or_404(
            PatientDoctorMapping,
            id=id,
            user=request.user
        )

        mapping.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
