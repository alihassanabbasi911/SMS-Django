from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.loginUser, name='login'),
    path('password-reset/', views.passwordReset, name='password_reset'),
    path('set-password/', views.setPassword, name='set_password'),
    # path('guardian-list/', views.guardian_list, name='guardian_list'), 
    path('course-list/', views.course_list, name='course_list'), 
    path('timetable-list/', views.timetable_list, name='timetable_list'), 
    path('announcement-list/', views.announcement_list, name='announcement_list'), 
    path('result-list/', views.result_list, name='result_list'),
    path('profile/', views.profile_view, name='profile_view'), 
    path('announcement/<int:pk>/', views.announcement_detail, name='announcement_detail'),
    # path('timetable-create/', views.timetable_create, name='timetable_create'),
    path('timetable-show/', views.timetable_list, name='timetable_grid'),
    path('profile-view/', views.profile_view, name='profile_view'),
    path('profile-edit/', views.profile_edit, name='profile_edit'),
    path('logout/', views.logoutUser, name='logout'),
    path('result-upload/', views.result_upload, name='result_upload'),
    path('dashboard-teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('result-view-student/', views.result_view_student, name='result_view_student'),
    path('guardian-view/', views.guardian_view, name='guardian_view'),
    path('guardian-edit/<int:pk>/', views.guardian_edit, name='guardian_edit'),
] + static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)