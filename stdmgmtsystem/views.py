from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.utils.timezone import now
from django.db import transaction
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model as User
from django.urls import reverse
from .models import Announcement, Course, Exam, Guardian, Result, Student, Timetable


def loginUser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_superuser:
                return redirect(reverse('admin:index'))

            if not user.last_login:
                return redirect('set_password')

            if user.is_staff:
                return redirect('teacher_dashboard')

            return redirect('student_dashboard')

    return render(request, "auth/login.html")

def passwordReset(request):
    return HttpResponse("Contact admin to reset your password.")

def setPassword(request):
    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:
            return HttpResponse("Passwords do not match. Please try again.")

        user = request.user
        user.set_password(new_password)
        user.save()
        return redirect('login')
    return render(request,"auth/first_password_setup.html")

@login_required
def teacher_dashboard(request):
    staff = request.user.staff
    timetable_qs = Timetable.objects.filter(teacher=staff).select_related(
        "section", "course", "room"
    )

    assigned_sections = timetable_qs.values(
        "section__id", 
        "section__name",
        "section__grade__name"
    ).distinct()

    assigned_classes_list = [
        {
            "name": f"{s['section__grade__name']} - {s['section__name']}",
            "student_count": Student.objects.filter(section_id=s["section__id"]).count()
        }
        for s in assigned_sections
    ]

    section_ids = timetable_qs.values_list("section", flat=True)
    class_students = Student.objects.filter(section_id__in=section_ids).select_related("userProfile")

    recent_uploads = Result.objects.filter(
        created_by=staff
    ).select_related("exam", "course").order_by("-created_at")[:10]

    
    active_exam_list = Exam.objects.filter(
        endDate__gte=now().date(),startDate__lte=now().date()
    ).order_by("startDate")[:5]

    return render(request, "dashboards/teacher_dashboard.html", {
        "assigned_classes_list": assigned_classes_list,
        "class_students": class_students,
        "recent_uploads": recent_uploads,
        "active_exam_list": active_exam_list,
        "total_students": class_students.count(),
        "assigned_classes": assigned_sections.count(),
        "active_exams": active_exam_list.count(),
        "results_uploaded": recent_uploads.count(),
    })

@login_required
def student_dashboard(request):
    student = request.user.student

    recent_results = (
        Result.objects
        .filter(student=student)
        .select_related("course")
        .order_by("-id")[:5]
    )

    results_data = []
    total_percentage = 0

    for result in recent_results:
        percentage = (
            round((result.marks_obtained / result.total_marks) * 100)
            if result.total_marks else 0
        )

        total_percentage += percentage

        results_data.append({
            "subject": result.course.name,
            "obtained": result.marks_obtained,
            "total": result.total_marks,
            "percentage": percentage,
        })

    average = (
        round(total_percentage / len(results_data))
        if results_data else 0
    )

    todays_classes = (
        Timetable.objects
        .filter(section=student.section)
        .select_related("course", "teacher")
        .order_by("start_time")
    )

    announcements = Announcement.objects.order_by("-createdAt")[:5]
    

    context = {
        "student": {
            "roll_number": request.user.username,
            "average": average,
            "grade": student.grade if hasattr(student, "grade") else "-",
            "attendance": getattr(student, "attendance_percentage", 0),
        },
        "recent_results": results_data,
        "todays_classes": todays_classes,
        "announcements": announcements,
    }

    return render(
        request,
        "dashboards/student_dashboard.html",
        context
    )

@login_required
def result_upload(request):
    if request.method == 'POST':
        examId = request.POST.get("exam_id")
        courseId = request.POST.get("course_id")
        studentIds = request.POST.getlist("student_ids")
        total_marks = request.POST.get("total_marks")
        if examId is None or courseId is None:
            return HttpResponse("Exam and Course Selection is Mendatory. Please Select them to continue")
        with transaction.atomic():
            for id in studentIds:
                obtained_marks = request.POST.get(f"marks_{id}")
                if obtained_marks is None or obtained_marks == "":
                    continue
                Result.objects.create(
                    exam_id=examId,
                    course_id = courseId,
                    student_id = id,
                    marks_obtained=float(obtained_marks),
                    total_marks = float(total_marks),
                    created_by = request.user.staff
                 )
        return redirect('result_upload')
    else:
        students = Student.objects.select_related("userProfile").all()
        courses = Course.objects.all()
        exams = Exam.objects.all()
        timetable = Timetable.objects.all()
        class_students =[]
        for std in students:
            for t in timetable:
                if t.section_id == std.section_id and t.teacher.userProfile == request.user:
                    class_students.append(std)
        upload_history = Result.objects.filter(created_by=request.user.staff).select_related("exam", "course").order_by("-created_at")[:10]
        return render(request,"results/result_upload.html",{
            "class_students": class_students,
            "courses": courses,
            "exams": exams,
            "upload_history": upload_history,
        })
                    


def guardian_edit(request, pk):
    guardian = Guardian.objects.get(id=pk)
    if request.method == 'POST':
        guardian.fullName = request.POST.get('fullName')
        guardian.phoneNumber = request.POST.get('phoneNumber')
        guardian.relationship = request.POST.get('relationship')
        guardian.email = request.POST.get('email')
        guardian.save()
        return redirect('guardian_view')

    return render(request,"guardians/guardian_edit.html", {"guardian": guardian})

def guardian_view(request):
    return render(request,"guardians/guardian_view.html")

@login_required
def course_list(request):
    return render(request,"courses/course_list.html")

@login_required
def timetable_list(request):
    slots = Timetable.objects.all().order_by("day", "start_time")
    context = {
        "timetable_slots": slots, 
    }

    return render(request, "timetable/timetable_grid.html", context)

@login_required
def announcement_list(request):
    print("Fetching announcements for user:", request.user.username)
    announcements = Announcement.objects.all().order_by('-createdAt')
    return render(request,"announcements/announcement_list.html",{"announcements": announcements})


@login_required
def result_list(request):
    return render(request,"results/result_list.html")

@login_required
def result_view_student(request):
    return render(request,"results/result_view_student.html")

@login_required
def profile_view(request):
    profile = request.user.userProfile
    return render(request,"profiles/profile_view.html", {"profile": profile})

@login_required
def announcement_create(request):
     if request.method == 'POST':
        title = request.POST.get('title')
        body = request.POST.get('body')
        category = request.POST.get('category')
        priority = request.POST.get('priority')
        print(f"Received Announcement - Title: {title}, Body: {body}, Category: {category}, Priority: {priority}")
        announcement = Announcement(title=title, body=body, category=category, priority=priority)
        announcement.save()
        return HttpResponse("Announcement created successfully!")

     return render(request,"announcements/announcement_create.html")

@login_required
def announcement_detail(request, pk):
    announcement = Announcement.objects.get(id=pk)
    return render(request,"announcements/announcement_detail.html",{"announcement": announcement})

@login_required
def logoutUser(request):
    logout(request)
    return redirect("login")

@login_required
def profile_view(request):
    profile = request.user
    return render(request,"profiles/profile_view.html", {"profile": profile})

def profile_edit(request):
    profile = request.user
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone_number = request.POST.get("phone")
        address = request.POST.get("address")
        profile_image = request.FILES.get("profileImage")

        profile.first_name = first_name
        profile.last_name = last_name
        profile.email = email
        profile.phoneNumber = phone_number
        profile.address = address
        if profile_image:
            profile.profileImage = profile_image
        profile.save()

        return redirect("profile_view")
    return render(request,"profiles/profile_edit.html", {"profile": profile})
