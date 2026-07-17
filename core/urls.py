from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('start/', views.start_session, name='start_session'),
    path('quiz/<int:session_id>/', views.quiz, name='quiz'),
    path('quiz/<int:session_id>/submit/', views.submit_answer, name='submit_answer'),
    path('quiz/<int:session_id>/complete/', views.complete_session, name='complete_session'),
    path('results/<int:session_id>/', views.results, name='results'),
    path('run-code/', views.run_code, name='run_code'),
    path('study-guide/', views.study_guide, name='study_guide'),
]
