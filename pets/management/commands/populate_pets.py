from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from pets.models import PetCategory, Pet
import random

DOG_IMAGES = [
    'dogs/brown_fluffy.png',
    'dogs/fluffy.png',
    'dogs/German_Shepard.png',
    'dogs/husky.png',
    'dogs/labradoe.png',
    'dogs/pitbull.png',
    'dogs/rottweiver.png',
]

CAT_IMAGES = [
    'cats/blackcat.png',
    'cats/Domesticcat.png',
    'cats/lazycat.png',
    'cats/normalcat.png',
    'cats/orangecat.png',
]

RABBIT_IMAGES = [
    'rabbits/rabbit.png',
    'rabbits/rabbit1.png',
    'rabbits/rabbit2.png',
    'rabbits/rabbit3.png',
    'rabbits/rabbit4.png',
    'rabbits/rabbit5.png',
]

class Command(BaseCommand):
    help = 'Populate the database with sample pet data'

    def handle(self, *args, **options):
        self.stdout.write('Creating/Updating pet categories...')

        categories_data = [
            ('Dogs', 'Loyal and loving companions, perfect for families and individuals alike.', DOG_IMAGES[0]),
            ('Cats', 'Independent and graceful pets, ideal for busy households.', CAT_IMAGES[0]),
            ('Rabbits', 'Gentle and quiet pets, great for apartment living.', RABBIT_IMAGES[0]),
        ]

        for name, desc, img in categories_data:
            category, created = PetCategory.objects.get_or_create(name=name)
            category.description = desc
            category.image = img
            category.save()
            self.stdout.write(f'Category ready: {category.name}')

        self.stdout.write('Creating/Updating pets...')

        def random_price_for(category_name: str) -> float:
            if category_name == 'Dogs':
                return round(random.uniform(200, 1500), 2)
            if category_name == 'Cats':
                return round(random.uniform(150, 1000), 2)
            if category_name == 'Rabbits':
                return round(random.uniform(50, 300), 2)
            return round(random.uniform(100, 800), 2)

        def pick_image(category_name: str) -> str:
            if category_name == 'Dogs':
                return random.choice(DOG_IMAGES)
            if category_name == 'Cats':
                return random.choice(CAT_IMAGES)
            if category_name == 'Rabbits':
                return random.choice(RABBIT_IMAGES)
            return 'wallpaper.png'

        pets_seed = [
            ('Buddy', 'Golden Retriever', 2, 'Dogs'),
            ('Max', 'German Shepherd', 3, 'Dogs'),
            ('Luna', 'Husky', 1, 'Dogs'),
            ('Rocky', 'Boxer', 4, 'Dogs'),
            ('Daisy', 'Labrador Retriever', 2, 'Dogs'),
            ('Charlie', 'Beagle', 3, 'Dogs'),
            ('Whiskers', 'Persian', 2, 'Cats'),
            ('Shadow', 'Maine Coon', 1, 'Cats'),
            ('Mittens', 'Siamese', 3, 'Cats'),
            ('Fluffy', 'Ragdoll', 2, 'Cats'),
            ('Tiger', 'Tabby', 4, 'Cats'),
            ('Snowball', 'British Shorthair', 1, 'Cats'),
            ('Hoppy', 'Holland Lop', 1, 'Rabbits'),
            ('Thumper', 'Netherland Dwarf', 2, 'Rabbits'),
            ('Cotton', 'Angora', 1, 'Rabbits'),
            ('Bunny', 'Rex', 3, 'Rabbits'),
            ('Pumpkin', 'Lionhead', 1, 'Rabbits'),
            ('Cinnamon', 'Mini Rex', 2, 'Rabbits'),
        ]

        for name, breed, age, cat_name in pets_seed:
            category = PetCategory.objects.get(name=cat_name)
            pet, _ = Pet.objects.get_or_create(name=name, breed=breed, defaults={'category': category})
            pet.category = category
            pet.age = age
            pet.price = random_price_for(cat_name)
            pet.description = f'{name} is a lovely {breed} looking for a forever home.'
            pet.image = pick_image(cat_name)
            pet.is_available = True
            pet.save()
            self.stdout.write(f'Pet ready: {pet.name}')

        self.stdout.write(self.style.SUCCESS('Images and data updated to existing PNG files.'))

        if not User.objects.filter(is_superuser=True).exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@petstore.com',
                password='admin123',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Superuser created: admin/admin123'))
