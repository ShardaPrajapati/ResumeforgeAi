import json
import os
from datetime import datetime


class StorageService:

    DATABASE = "database/resumes.json"

    @classmethod
    def initialize(cls):
        os.makedirs("database", exist_ok=True)

        if not os.path.exists(cls.DATABASE):
            with open(cls.DATABASE, "w") as file:
                json.dump([], file, indent=4)

    @classmethod
    def load_all(cls):

        cls.initialize()

        with open(cls.DATABASE, "r") as file:
            return json.load(file)

    @classmethod
    def save_resume(cls, resume_data):

        resumes = cls.load_all()

        resume_data["updated_at"] = datetime.now().strftime("%d-%m-%Y %H:%M")

        resumes.append(resume_data)

        with open(cls.DATABASE, "w") as file:
            json.dump(resumes, file, indent=4)

    @classmethod
    def update_resume(cls, index, resume_data):

        resumes = cls.load_all()

        if index < len(resumes):
            resume_data["updated_at"] = datetime.now().strftime("%d-%m-%Y %H:%M")
            resumes[index] = resume_data

            with open(cls.DATABASE, "w") as file:
                json.dump(resumes, file, indent=4)

    @classmethod
    def delete_resume(cls, index):

        resumes = cls.load_all()

        if index < len(resumes):
            resumes.pop(index)

            with open(cls.DATABASE, "w") as file:
                json.dump(resumes, file, indent=4)

    @classmethod
    def get_resume(cls, index):

        resumes = cls.load_all()

        if index < len(resumes):
            return resumes[index]

        return None