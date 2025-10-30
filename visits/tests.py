from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Worker, Unit, Visit


class WorkerModelTest(TestCase):
    """Test cases for Worker model."""
    
    def test_create_worker(self):
        worker = Worker.objects.create(
            name="John Doe",
            phone_number="1234567890"
        )
        self.assertEqual(worker.name, "John Doe")
        self.assertEqual(worker.phone_number, "1234567890")
        self.assertEqual(str(worker), "John Doe")


class UnitModelTest(TestCase):
    """Test cases for Unit model."""
    
    def setUp(self):
        self.worker = Worker.objects.create(
            name="John Doe",
            phone_number="1234567890"
        )
    
    def test_create_unit(self):
        unit = Unit.objects.create(
            name="Building A",
            worker=self.worker
        )
        self.assertEqual(unit.name, "Building A")
        self.assertEqual(unit.worker, self.worker)
        self.assertEqual(str(unit), "Building A")


class VisitModelTest(TestCase):
    """Test cases for Visit model."""
    
    def setUp(self):
        self.worker = Worker.objects.create(
            name="John Doe",
            phone_number="1234567890"
        )
        self.unit = Unit.objects.create(
            name="Building A",
            worker=self.worker
        )
    
    def test_create_visit(self):
        visit = Visit.objects.create(
            unit=self.unit,
            latitude=40.7128,
            longitude=-74.0060
        )
        self.assertEqual(visit.unit, self.unit)
        self.assertEqual(visit.latitude, 40.7128)
        self.assertEqual(visit.longitude, -74.0060)
        self.assertIsNotNone(visit.datetime)


class UnitListAPITest(APITestCase):
    """Test cases for Unit List API endpoint."""
    
    def setUp(self):
        self.worker1 = Worker.objects.create(
            name="John Doe",
            phone_number="1234567890"
        )
        self.worker2 = Worker.objects.create(
            name="Jane Smith",
            phone_number="0987654321"
        )
        self.unit1 = Unit.objects.create(
            name="Building A",
            worker=self.worker1
        )
        self.unit2 = Unit.objects.create(
            name="Building B",
            worker=self.worker1
        )
        self.unit3 = Unit.objects.create(
            name="Building C",
            worker=self.worker2
        )
    
    def test_get_units_success(self):
        url = reverse('unit-list')
        response = self.client.get(url, {'phone_number': '1234567890'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['units']), 2)
    
    def test_get_units_no_phone_number(self):
        url = reverse('unit-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_get_units_invalid_phone_number(self):
        url = reverse('unit-list')
        response = self.client.get(url, {'phone_number': '9999999999'})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class VisitCreateAPITest(APITestCase):
    """Test cases for Visit Create API endpoint."""
    
    def setUp(self):
        self.worker = Worker.objects.create(
            name="John Doe",
            phone_number="1234567890"
        )
        self.unit = Unit.objects.create(
            name="Building A",
            worker=self.worker
        )
    
    def test_create_visit_success(self):
        url = reverse('visit-create')
        data = {
            'phone_number': '1234567890',
            'unit_pk': self.unit.pk,
            'latitude': 40.7128,
            'longitude': -74.0060
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('visit_pk', response.data)
        self.assertIn('datetime', response.data)
    
    def test_create_visit_no_phone_number(self):
        url = reverse('visit-create')
        data = {
            'unit_pk': self.unit.pk,
            'latitude': 40.7128,
            'longitude': -74.0060
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_create_visit_phone_not_linked_to_unit(self):
        other_worker = Worker.objects.create(
            name="Jane Smith",
            phone_number="0987654321"
        )
        url = reverse('visit-create')
        data = {
            'phone_number': '0987654321',
            'unit_pk': self.unit.pk,
            'latitude': 40.7128,
            'longitude': -74.0060
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_create_visit_invalid_unit(self):
        url = reverse('visit-create')
        data = {
            'phone_number': '1234567890',
            'unit_pk': 9999,
            'latitude': 40.7128,
            'longitude': -74.0060
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('unit_pk', response.data)
