# Flask SQLAlchemy Workout API

## Description

A Flask REST API for managing workouts and exercises. The project uses Flask, SQLAlchemy, Marshmallow, and SQLite to perform CRUD operations and manage relationships between workouts and exercises.

## Installation
cd Application-Backend
pipenv install
pipenv shell
flask --app server/app.py db upgrade
python server/seed.py
python server/app.py


The server runs on `http://127.0.0.1:5555`.

## API Endpoints

* GET /workouts
* GET /workouts/<id>
* POST /workouts
* DELETE /workouts/<id>
* GET /exercises
* GET /exercises/<id>
* POST /exercises
* DELETE /exercises/<id>
* POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises

## Technologies

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite

