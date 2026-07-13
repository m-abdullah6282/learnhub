from django.urls import path
from . import views

urlpatterns = [
    path('enroll/<int:pk>/', views.enroll_course, name='enroll_course'),
    path('my-enrollments/', views.my_enrollments, name='my_enrollments'),
    path('lesson/<int:pk>/complete/', views.mark_lesson_complete, name='mark_lesson_complete'),
    path('course/<int:pk>/review/', views.add_review, name='add_review'),
    path('wishlist/add/<int:pk>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/', views.my_wishlist, name='my_wishlist'),
]