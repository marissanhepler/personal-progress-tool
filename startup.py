import os
from pathlib import Path
from datetime import datetime

#declaring class types and money variables
class startup(object):
    def __init__(self):
        self.athleticism = 0
        self.intelligence = 0
        self.social = 0
        self.endurance = 0
        self.vitality = 0
        self.creativity = 0
        self.job = 0
        self.writing = 0
        self.cooking = 0
        self.chores = 0
        self.money = 0
        self.date = datetime.now()
        self.name = "Marissa"

    def write_to_exp_file(self, file_name = 'user_data/previous_exp.txt'):
        #checks if directory is made and if not, makes it
        os.makedirs(os.path.dirname(file_name), exist_ok=True)

        #write all the variables into file to be loaded later
        with open(file_name, 'w') as file:
            for var_name, value in self.__dict__.items():
                file.write(f'{var_name}, {value}\n') 

    def print_stats(self):
        for var_name, value in self.__dict__.items():
            print(f'{var_name}: {value}\n')

    def load_stats(self):
        # Check if previous experience file exists
        if os.path.exists("user_data/previous_experience.txt"):
            with open("user_data/previous_experience.txt", "r") as file:
                lines = file.readlines()

                if len(lines) >= 9:
                    project_app.athleticism = int(lines[0].split(',')[-1])
                    project_app.intelligence = int(lines[1].split(',')[-1])
                    project_app.social = int(lines[2].split(',')[-1])
                    project_app.endurance = int(lines[3].split(',')[-1])
                    project_app.vitality = int(lines[4].split(',')[-1])
                    project_app.creativity = int(lines[5].split(',')[-1])
                    project_app.job = int(lines[6].split(',')[-1])
                    project_app.writing = int(lines[7].split(',')[-1])
                    project_app.cooking = int(lines[8].split(',')[-1])
                    project_app.chores = int(lines[9].split(',')[-1])
                    project_app.money = int(lines[10].split(',')[-1])
                    project_app.date = datetime.fromisoformat((lines[11].split(',')[-1]).strip())
                    project_app.name = (lines[12].split(',')[-1])

            self.print_stats()
            print(f"Welcome back {project_app.name.strip()}!")
        else:
            project_app.write_to_exp_file("user_data/previous_experience.txt")
            self.print_stats()

# Initialize the project application
project_app = startup()
project_app.load_stats()
