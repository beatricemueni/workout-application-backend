from marshmallow import Schema, fields, validates, ValidationError


# -----------------------------
# Exercise Schema
# -----------------------------
class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool()

    @validates("name")
    def validate_name(self, value):
        if len(value.strip()) < 3:
            raise ValidationError("Exercise name must be at least 3 characters.")

    @validates("category")
    def validate_category(self, value):
        if len(value.strip()) == 0:
            raise ValidationError("Category cannot be empty.")


# -----------------------------
# WorkoutExercise Schema
# -----------------------------
class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    reps = fields.Int()
    sets = fields.Int()
    duration_seconds = fields.Int()

    exercise = fields.Nested(ExerciseSchema)

    @validates("sets")
    def validate_sets(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Sets must be greater than 0.")

    @validates("reps")
    def validate_reps(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Reps must be greater than 0.")


# -----------------------------
# Workout Schema
# -----------------------------
class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str()

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True
    )

    @validates("duration_minutes")
    def validate_duration(self, value):
        if value <= 0:
            raise ValidationError("Duration must be greater than 0.")