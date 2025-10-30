from django.core.management.base import BaseCommand
from visits.models import Worker, Unit, Visit


class Command(BaseCommand):
    help = 'Create sample data for testing the API'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create workers
        worker1, created = Worker.objects.get_or_create(
            phone_number='1234567890',
            defaults={'name': 'John Doe'}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created worker: {worker1.name}'))

        worker2, created = Worker.objects.get_or_create(
            phone_number='0987654321',
            defaults={'name': 'Jane Smith'}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created worker: {worker2.name}'))

        # Create units
        unit1, created = Unit.objects.get_or_create(
            name='Building A',
            defaults={'worker': worker1}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created unit: {unit1.name}'))

        unit2, created = Unit.objects.get_or_create(
            name='Building B',
            defaults={'worker': worker1}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created unit: {unit2.name}'))

        unit3, created = Unit.objects.get_or_create(
            name='Building C',
            defaults={'worker': worker2}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created unit: {unit3.name}'))

        # Create sample visits
        visit1, created = Visit.objects.get_or_create(
            unit=unit1,
            latitude=40.7128,
            longitude=-74.0060,
            defaults={}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created visit for {unit1.name}'))

        visit2, created = Visit.objects.get_or_create(
            unit=unit2,
            latitude=34.0522,
            longitude=-118.2437,
            defaults={}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created visit for {unit2.name}'))

        self.stdout.write(self.style.SUCCESS('Sample data creation completed!'))
        self.stdout.write('\nYou can now test the API with:')
        self.stdout.write('  Phone: 1234567890 (John Doe) - Has access to Building A and B')
        self.stdout.write('  Phone: 0987654321 (Jane Smith) - Has access to Building C')
