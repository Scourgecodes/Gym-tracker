import json
from datetime import datetime

class Exercise:
    def __init__(self, name, weight, sets, reps):
        self.name = name
        self.weight = weight
        self.sets = sets
        self.reps = reps

    def to_dict(self):
        return {
            "name": self.name,
            "weight": self.weight,
            "sets": self.sets,
            "reps": self.reps
        }

class GymTracker:
    def __init__(self, filename="gym_log.json"):
        self.filename = filename
        self.load_data()

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = {}

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.data, f, indent=4)

    def log_workout(self, name, weight, sets, reps):
        date_str = datetime.now().strftime("%Y-%m-%d")
        exercise = Exercise(name, weight, sets, reps)
        
        if date_str not in self.data:
            self.data[date_str] = []
            
        self.data[date_str].append(exercise.to_dict())
        self.save_data()
        print(f"Successfully logged: {name} ({weight} kg, {sets} sets x {reps} reps)!")

    def view_history(self):
        if not self.data:
            print("No workouts recorded yet!")
            return
        print("\n=== YOUR WORKOUT LOG HISTORY ===")
        for date, exercises in self.data.items():
            print(f"\nDate: {date}")
            for ex in exercises:
                print(f"  - {ex['name']}: {ex['weight']} kg | {ex['sets']} sets x {ex['reps']} reps")

if __name__ == "__main__":
    tracker = GymTracker()
    print("=== Hermione Gym Workout Tracker ===")
    print("1. Log a new exercise")
    print("2. View workout history")
    print("3. Exit")
    print("-" * 35)
    
    while True:
        choice = input("Select an option (1-3): ").strip()
        
        if choice == "1":
            name = input("Enter exercise name (e.g., Bench Press): ").strip()
            try:
                weight = float(input("Enter weight used in kg: "))
                sets = int(input("Enter number of sets: "))
                reps = int(input("Enter number of reps per set: "))
                tracker.log_workout(name, weight, sets, reps)
            except ValueError:
                print("Error: Weight, sets, and reps must be valid numbers.")
                
        elif choice == "2":
            tracker.view_history()
            
        elif choice == "3":
            print("Shutting down Gym Tracker. Keep grinding! Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")
        print("-" * 35) 
