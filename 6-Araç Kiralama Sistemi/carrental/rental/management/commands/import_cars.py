import csv
from django.core.management.base import BaseCommand
from rental.models import Car, City, Branch

class Command(BaseCommand):
    help = 'CSV dosyasından araçları yükler'

    def handle(self, *args, **kwargs):
        with open('cars.csv', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                city, _ = City.objects.get_or_create(city_name=row['city'])
                branch, _ = Branch.objects.get_or_create(city=city, branch_name=row['branch'])
                Car.objects.get_or_create(
                    brand=row['brand'],
                    model=row['model'],
                    segment=row['segment'],
                    fuel=row['fuel'],
                    gear=row['gear'],
                    daily_price=row['daily_price'],
                    branch=branch,
                )
        self.stdout.write('Araçlar başarıyla yüklendi!')