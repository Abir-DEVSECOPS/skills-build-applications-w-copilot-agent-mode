from django.core.management.base import BaseCommand
from octofit_tracker.models import Team, User, Activity, Workout, Leaderboard
from django.utils import timezone

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Deleting old data...'))
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        User.objects.all().delete()
        Team.objects.all().delete()
        Workout.objects.all().delete()

        self.stdout.write(self.style.SUCCESS('Creating teams...'))
        marvel = Team.objects.create(name='Marvel', description='Team Marvel Superheroes')
        dc = Team.objects.create(name='DC', description='Team DC Superheroes')

        self.stdout.write(self.style.SUCCESS('Creating users...'))
        users = [
            User.objects.create(email='tony@stark.com', name='Tony Stark', team=marvel, is_superhero=True),
            User.objects.create(email='steve@rogers.com', name='Steve Rogers', team=marvel, is_superhero=True),
            User.objects.create(email='bruce@wayne.com', name='Bruce Wayne', team=dc, is_superhero=True),
            User.objects.create(email='clark@kent.com', name='Clark Kent', team=dc, is_superhero=True),
        ]

        self.stdout.write(self.style.SUCCESS('Creating activities...'))
        Activity.objects.create(user=users[0], activity_type='Iron Suit Training', duration_minutes=60, date=timezone.now())
        Activity.objects.create(user=users[1], activity_type='Shield Throwing', duration_minutes=45, date=timezone.now())
        Activity.objects.create(user=users[2], activity_type='Martial Arts', duration_minutes=50, date=timezone.now())
        Activity.objects.create(user=users[3], activity_type='Flight', duration_minutes=70, date=timezone.now())

        self.stdout.write(self.style.SUCCESS('Creating workouts...'))
        w1 = Workout.objects.create(name='Super Strength', description='Strength workout for superheroes')
        w2 = Workout.objects.create(name='Agility Training', description='Agility and speed workout')
        w1.suggested_for.set([marvel, dc])
        w2.suggested_for.set([marvel, dc])

        self.stdout.write(self.style.SUCCESS('Creating leaderboards...'))
        Leaderboard.objects.create(team=marvel, total_points=200, rank=1)
        Leaderboard.objects.create(team=dc, total_points=180, rank=2)

        self.stdout.write(self.style.SUCCESS('Database populated with test data!'))
