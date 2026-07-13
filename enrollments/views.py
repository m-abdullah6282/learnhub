from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from users.permissions import IsStudent
from .models import Enrollment, Progress, Review, Wishlist, Certificate
from courses.models import Course, Lesson


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsStudent])
def enroll_course(request, pk):
    try:
        course = Course.objects.get(id=pk, status='published')
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    if Enrollment.objects.filter(
        student=request.user,
        course=course
    ).exists():
        return Response(
            {'error': 'Already enrolled'},
            status=400
        )

    Enrollment.objects.create(
        student=request.user,
        course=course
    )

    return Response({
        'message': 'Enrolled successfully'
    }, status=201)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_enrollments(request):
    enrollments = Enrollment.objects.filter(
        student=request.user
    ).select_related('course')

    data = []
    for enrollment in enrollments:
        data.append({
            'course_id': enrollment.course.id,
            'course_title': enrollment.course.title,
            'enrolled_at': enrollment.enrolled_at,
        })

    return Response(data, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsStudent])
def mark_lesson_complete(request, pk):
    try:
        lesson = Lesson.objects.get(id=pk)
    except Lesson.DoesNotExist:
        return Response(
            {'error': 'Lesson not found'},
            status=404
        )

    progress, created = Progress.objects.get_or_create(
        student=request.user,
        lesson=lesson,
        defaults={'is_completed': True}
    )

    if not created:
        progress.is_completed = True
        progress.save()

    return Response({
        'message': 'Lesson marked as complete'
    }, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsStudent])
def add_review(request, pk):
    try:
        course = Course.objects.get(id=pk)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    if not Enrollment.objects.filter(
        student=request.user,
        course=course
    ).exists():
        return Response(
            {'error': 'You must be enrolled to review'},
            status=403
        )

    if Review.objects.filter(
        student=request.user,
        course=course
    ).exists():
        return Response(
            {'error': 'Already reviewed'},
            status=400
        )

    rating = request.data.get('rating', 5)
    comment = request.data.get('comment', '')

    Review.objects.create(
        student=request.user,
        course=course,
        rating=rating,
        comment=comment
    )

    return Response({
        'message': 'Review added successfully'
    }, status=201)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsStudent])
def add_to_wishlist(request, pk):
    try:
        course = Course.objects.get(id=pk)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    wishlist, created = Wishlist.objects.get_or_create(
        student=request.user,
        course=course
    )

    if not created:
        return Response(
            {'error': 'Already in wishlist'},
            status=400
        )

    return Response({
        'message': 'Added to wishlist'
    }, status=201)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_wishlist(request):
    wishlist = Wishlist.objects.filter(
        student=request.user
    ).select_related('course')

    data = []
    for item in wishlist:
        data.append({
            'course_id': item.course.id,
            'course_title': item.course.title,
            'price': item.course.price,
        })

    return Response(data, status=200)