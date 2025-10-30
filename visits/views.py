from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Worker, Unit, Visit
from .serializers import UnitListSerializer, VisitCreateSerializer, VisitResponseSerializer


class UnitListView(APIView):
    """
    API endpoint to get the list of units linked to a worker.
    
    Query parameter: phone_number (required)
    """
    
    def get(self, request):
        phone_number = request.query_params.get('phone_number')
        
        if not phone_number:
            return Response(
                {'error': 'phone_number parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get worker by phone number
        try:
            worker = Worker.objects.get(phone_number=phone_number)
        except Worker.DoesNotExist:
            return Response(
                {'error': 'Worker with this phone number does not exist'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Get units for this worker
        units = Unit.objects.filter(worker=worker)
        serializer = UnitListSerializer(units, many=True)
        
        return Response({'units': serializer.data}, status=status.HTTP_200_OK)


class VisitCreateView(APIView):
    """
    API endpoint to create a visit.
    
    Request body:
    - phone_number (required): Worker's phone number
    - unit_pk (required): Unit primary key
    - latitude (required): GPS latitude
    - longitude (required): GPS longitude
    """
    
    def post(self, request):
        phone_number = request.data.get('phone_number')
        
        if not phone_number:
            return Response(
                {'error': 'phone_number is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Validate the input data
        serializer = VisitCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get the unit
        unit_pk = serializer.validated_data['unit_pk']
        unit = get_object_or_404(Unit, pk=unit_pk)
        
        # Check if the phone number is linked to the unit
        if unit.worker.phone_number != phone_number:
            return Response(
                {'error': 'This phone number is not linked to the specified unit'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Create the visit with current datetime (auto_now_add)
        visit = Visit.objects.create(
            unit=unit,
            latitude=serializer.validated_data['latitude'],
            longitude=serializer.validated_data['longitude']
        )
        
        # Return the response
        response_serializer = VisitResponseSerializer(visit)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)
