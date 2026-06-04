from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from . import models

admin.site.register(models.UserProfile, UserAdmin)
admin.site.register(models.Announcement)
admin.site.register(models.Course)
admin.site.register(models.Result)
admin.site.register(models.Staff)
admin.site.register(models.Exam)
admin.site.register(models.Grade)
admin.site.register(models.Guardian)
admin.site.register(models.Section)
admin.site.register(models.Student)
admin.site.register(models.Timetable)
admin.site.register(models.Room)



