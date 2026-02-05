from django.db import models


class Student(models.Model):
    # Module 1: Student info
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class Education(models.Model):
    # Module 2: Education info linked to a Student
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="educations"
    )
    institution_name = models.CharField(max_length=255)
    degree = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.degree} at {self.institution_name}"
