"""
Management command to populate US states in the database.
Run with: python manage.py populate_us_states
"""
from django.core.management.base import BaseCommand
from app.models import stateModel

US_STATES = [
    'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California',
    'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia',
    'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa',
    'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland',
    'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri',
    'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey',
    'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio',
    'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina',
    'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont',
    'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'
]


class Command(BaseCommand):
    help = 'Populates the database with United States states'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing states before adding new ones',
        )

    def handle(self, *args, **options):
        if options['clear']:
            stateModel.objects.all().delete()
            self.stdout.write(
                self.style.WARNING('Cleared all existing states.')
            )

        created_count = 0
        updated_count = 0

        for state_name in US_STATES:
            state, created = stateModel.objects.get_or_create(
                state_name=state_name
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created state: {state_name}')
                )
            else:
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f'State already exists: {state_name}')
                )

        total = stateModel.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f'\nCompleted! Created: {created_count}, '
                f'Already existed: {updated_count}, Total states: {total}'
            )
        )

