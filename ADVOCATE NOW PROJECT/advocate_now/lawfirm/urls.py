from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static
from .views import CustomPasswordResetView

urlpatterns = [
    path('', views.landing, name='landing'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('Book_lawyer/', views.Book_Lawyer, name='Book_Lawyer'),
    path('Appointments/', views.Appointments, name='Appointments'),
    path("feedback/", views.feedback_view, name="Feedback"),
    path("set_availability", views.set_availability, name='set_availability'),
    path('set_availability/delete/<int:slot_id>/', views.delete_availability, name='delete_availability'),
    path('lawyer/appointments/', views.lawyer_appointments, name='lawyer_appointments'),
    path('lawyer/appointments/cancel/<int:appt_id>/', views.cancel_appointment, name='cancel_appointment'),
    path('lawyer/appointments/complete/<int:appt_id>/', views.complete_appointment, name='complete_appointment'),
    path('appointments/cancel/<int:appt_id>/', views.cancel_appointment, name='cancel_appointment'),
    path("appointments/postpone/<int:appointment_id>/", views.postpone_appointment, name="postpone_appointment"),
    path('Case_track/', views.Case_track, name='Case_track'),
    path('Case_track/<int:case_id>/', views.case_detail, name='case_detail'),
    path('client/case-track/', views.client_case_track, name='client_case_track'),
    path('management/Case_track/', views.admin_case_track, name='admin_case_track'),
    path("case-report/", views.case_report, name="case_report"),
    path('management/cases/', views.admin_cases, name='admin_cases'),
    path('management/cases/delete/<int:case_id>/', views.delete_case, name='delete_case'),
    path('management/users/', views.manage_users, name='manage_users'),
    path('management/users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('management/users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('appointments/', views.manage_appointments, name='manage_appointments'),
    path('appointments/edit/<int:appointment_id>/', views.edit_appointment, name='edit_appointment'),
    path('appointments/delete/<int:appointment_id>/', views.delete_appointment, name='delete_appointment'),
    path('management/reports/', views.reports, name='reports'),


    path('case-duration/', views.case_duration, name='case_duration'),
    path('settings/', views.settings_view, name='settings'),
    path('management/edit-requests/', views.manage_edit_requests, name='manage_edit_requests'),
    path('lawyer/settings/', views.lawyer_settings_view, name='lawyer_settings'),
    # Dashboards
    path('client/dashboard/', views.client_dashboard, name='client_dashboard'),
    path('lawyer/dashboard/', views.lawyer_dashboard, name='lawyer_dashboard'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('password_reset/', CustomPasswordResetView.as_view(), name='password_reset'),

    path('password_reset/email/', auth_views.PasswordResetDoneView.as_view(template_name='law/password_reset_email.html'), name='password_reset_email'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='law/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='law/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='law/password_reset_complete.html'), name='password_reset_complete'),

]
