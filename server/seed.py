#!/usr/bin/env python3
from datetime import date
from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():

    # Clear existing data
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create Exercises
    squat = Exercise(name="Squat",category="Legs",equipment_needed=False)
    pushup = Exercise(name="Push-up",category="Chest",equipment_needed=False)
    deadlift = Exercise(name="Deadlift",category="Back",equipment_needed=True)

    db.session.add_all([squat, pushup, deadlift])
    db.session.commit()

    # Create Workouts
    workout1 = Workout(date=date(2026, 7, 27),duration_minutes=60,notes="Strength training")

    workout2 = Workout(date=date(2026, 7, 28),duration_minutes=45,notes="Upper body workout")

    db.session.add_all([workout1, workout2])
    db.session.commit()

    # Link Exercises to Workouts
    we1 = WorkoutExercise(workout_id=workout1.id,exercise_id=squat.id,sets=4,reps=10, duration_seconds=None)
    we2 = WorkoutExercise(workout_id=workout1.id,exercise_id=deadlift.id,sets=3,reps=8,duration_seconds=None)
    we3 = WorkoutExercise(workout_id=workout2.id,exercise_id=pushup.id,sets=3,reps=15,duration_seconds=None)

    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Database seeded successfully!")