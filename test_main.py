import unittest
import tempfile
import os
import csv
import io
from unittest.mock import patch
from contextlib import redirect_stdout
from main import log_workout, save_workout, view_workout_history


class TestGymTracker(unittest.TestCase):

    def setUp(self):
        self.original_directory = os.getcwd()
        self.test_directory = tempfile.TemporaryDirectory()
        os.chdir(self.test_directory.name)

        self.workout = {
            "date": "2026-11-28",
            "exercise": "Bench Press",
            "weight": 50.0,
            "sets": 3,
            "reps": 10
        }

    def tearDown(self):
        os.chdir(self.original_directory)
        self.test_directory.cleanup()

    def test_log_workout(self):
        with patch("builtins.input",
                   side_effect=["Bench Press", "50", "3", "10"]):
            workout = log_workout()

        self.assertEqual(workout["exercise"], "Bench Press")
        self.assertEqual(workout["weight"], 50.0)
        self.assertEqual(workout["sets"], 3)
        self.assertEqual(workout["reps"], 10)

    def test_invalid_input(self):
        inputs = ["", "Bench Press", "abc", "-50", "50", "0", "3", "-1", "10"]

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(io.StringIO()):
                workout = log_workout()

        self.assertEqual(workout["exercise"], "Bench Press")
        self.assertEqual(workout["weight"], 50.0)
        self.assertEqual(workout["sets"], 3)
        self.assertEqual(workout["reps"], 10)

    def test_save_workout(self):
        self.assertTrue(save_workout(self.workout))
        self.assertTrue(os.path.exists("workouts.csv"))

        with open("workouts.csv", "r", newline="") as file:
            workouts = list(csv.DictReader(file))

        self.assertEqual(len(workouts), 1)
        self.assertEqual(workouts[0]["exercise"], "Bench Press")

    def test_multiple_workouts(self):
        save_workout(self.workout)
        save_workout(self.workout)

        with open("workouts.csv", "r", newline="") as file:
            workouts = list(csv.DictReader(file))

        self.assertEqual(len(workouts), 2)
        self.assertTrue(all(w["exercise"] == "Bench Press" for w in workouts))

    def test_missing_history(self):
        output = io.StringIO()

        with redirect_stdout(output):
            view_workout_history()

        self.assertIn("No workouts recorded yet.", output.getvalue())

    def test_empty_history(self):
        with open("workouts.csv", "w") as file:
            pass

        output = io.StringIO()

        with redirect_stdout(output):
            view_workout_history()

        self.assertIn("No workouts recorded yet.", output.getvalue())

    def test_view_history(self):
        save_workout(self.workout)
        output = io.StringIO()

        with redirect_stdout(output):
            view_workout_history()

        self.assertIn("Bench Press", output.getvalue())
        self.assertIn("50.0", output.getvalue())


if __name__ == "__main__":
    unittest.main()
