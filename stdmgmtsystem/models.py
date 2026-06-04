from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError


class UserProfile(AbstractUser):
    phoneNumber = models.CharField(max_length=15)
    address = models.TextField()
    profileImage = models.ImageField(upload_to='uploads/',blank=True) 

    def __str__(self):
        return self.username

class Staff(models.Model):
    userProfile = models.OneToOneField(UserProfile,on_delete=models.CASCADE)
    joiningDate = models.DateField()
    salary = models.DecimalField(max_digits=10,decimal_places=2)  

    def __str__(self):
        return self.userProfile.username

class Grade(models.Model):
    name = models.CharField(max_length=20,unique=True) 
    def __str__(self):
        return self.name

class Section(models.Model):
    name = models.CharField(max_length=20)
    grade = models.ForeignKey(Grade, on_delete=models.CASCADE)
    
    def __str__(self):
        return f'{self.name} - {self.grade.name}'

    class Meta:
        unique_together = ('name', 'grade')

class Guardian(models.Model):
    fullName = models.CharField(max_length=100)
    phoneNumber = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    relationship = models.CharField(max_length=30)

    def __str__(self):
        return self.fullName

class Student(models.Model):
    userProfile = models.OneToOneField(UserProfile, on_delete=models.CASCADE, null=True)
    section = models.ForeignKey(Section,on_delete=models.SET_NULL,null=True)
    guardian = models.OneToOneField(Guardian,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.userProfile.username if self.userProfile else "No Profile"

class Course(models.Model):
    name = models.CharField(max_length=50) 
    code = models.CharField(unique=True,max_length=10)

    def __str__(self):
        return f'{self.name} ({self.code})'


class Announcement(models.Model):
    CATEGORY_CHOICES = [
        ('General', 'General'),
        ('Urgent', 'Urgent'),
        ('Academic', 'Academic'),
        ('Administration', 'Administration'),
        ('Events', 'Events'),
        ('Holiday', 'Holiday'),
        ('Other', 'Other'),
    ]

    PRIORITY_CHOICES = [
        ('Normal', 'Normal'),
        ('Urgent', 'Urgent'),
        ('High', 'High'),
    ]
    title = models.CharField(max_length=50)
    body = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='Normal')
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-createdAt']

class Exam(models.Model):
    name = models.CharField(max_length=50)  # Mid, Final, etc.
    startDate = models.DateField()
    endDate = models.DateField()

    def __str__(self):
        return self.name

    def clean(self):
        if self.startDate > self.endDate:
            raise ValidationError(
             "End date must be after start date."
                )

class Result(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    marks_obtained = models.FloatField()
    total_marks = models.FloatField()

    is_approved = models.BooleanField(default=False)
    created_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course} - {self.exam}"

    class Meta:
        unique_together = ('exam', 'student', 'course')
        permissions = [("can_approve_result", "Can approve result"),]

class Room(models.Model):
    name = models.CharField(max_length=30, unique=True)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Timetable(models.Model):
    DAY_CHOICES =[('MONDAY','Monday'),('TUESDAY','Tuesday'),('WEDNESDAY','Wednesday'),('THURSDAY','Thursday'),("FRIDAY",'Friday'),("SATURDAY","Saturday"),("SUNDAY","Sunday")]
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Staff, on_delete=models.CASCADE)
    day = models.CharField(choices=DAY_CHOICES,max_length=10)  # Monday, Tuesday...
    room = models.ForeignKey(Room,on_delete=models.CASCADE)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.section} - {self.course} - {self.day}"

    class Meta:
        unique_together = (('teacher', 'day', 'start_time'),('section', 'day', 'start_time'),('room', 'day', 'start_time'))
    
    def clean(self):

        if self.start_time >= self.end_time:
            raise ValidationError(
            "End time must be after start time."
            )

        teacher_conflict = Timetable.objects.filter(
            teacher=self.teacher,
            day=self.day,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
            ).exclude(pk=self.pk)

        if teacher_conflict.exists():
            raise ValidationError(
            "Teacher already has a class during this time."
            )

        section_conflict = Timetable.objects.filter(
            section=self.section,
            day=self.day,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
            ).exclude(pk=self.pk)

        if section_conflict.exists():
            raise ValidationError(
            "Section already has a class during this time."
            )

        room_conflict = Timetable.objects.filter(
            room=self.room,
            day=self.day,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
            ).exclude(pk=self.pk)

        if room_conflict.exists():
            raise ValidationError(
            "Room already booked during this time."
        )
        
        
       

