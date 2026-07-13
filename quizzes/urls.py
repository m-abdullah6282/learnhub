from django.urls import path
from . import views

urlpatterns = [
    path('lesson/<int:lesson_id>/create/', views.create_quiz, name='create_quiz'),
    path('<int:quiz_id>/question/add/', views.add_question, name='add_question'),
    path('<int:quiz_id>/', views.get_quiz, name='get_quiz'),
    path('<int:quiz_id>/submit/', views.submit_quiz, name='submit_quiz'),
]