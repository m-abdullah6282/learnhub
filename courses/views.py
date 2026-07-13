from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from users.permissions import IsInstructor
from .models import Course, Category


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsInstructor])
def create_course(request):
    data = request.data
    title = data.get('title')
    description = data.get('description')
    price = data.get('price', 0.00)
    level = data.get('level', 'beginner')
    category_id = data.get('category')

    if not title or not description:
        return Response(
            {'error': 'Title and description required'},
            status=400
        )

    course = Course.objects.create(
        title=title,
        description=description,
        price=price,
        level=level,
        instructor=request.user,
        category_id=category_id
    )

    return Response({
        'message': 'Course created successfully',
        'course_id': course.id,
        'title': course.title
    }, status=201)


@api_view(['GET'])
def course_list(request):
    courses = Course.objects.filter(
        status='published'
    ).select_related('instructor', 'category')

    data = []
    for course in courses:
        data.append({
            'id': course.id,
            'title': course.title,
            'description': course.description,
            'price': course.price,
            'level': course.level,
            'instructor': course.instructor.username,
            'category': course.category.name if course.category else None,
        })

    return Response(data, status=200)


@api_view(['GET'])
def course_detail(request, pk):
    try:
        course = Course.objects.get(id=pk, status='published')
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    return Response({
        'id': course.id,
        'title': course.title,
        'description': course.description,
        'price': course.price,
        'level': course.level,
        'instructor': course.instructor.username,
        'category': course.category.name if course.category else None,
    }, status=200)


@api_view(['PUT'])
@permission_classes([IsAuthenticated, IsInstructor])
def update_course(request, pk):
    try:
        course = Course.objects.get(id=pk, instructor=request.user)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    data = request.data
    course.title = data.get('title', course.title)
    course.description = data.get('description', course.description)
    course.price = data.get('price', course.price)
    course.level = data.get('level', course.level)
    course.save()

    return Response({
        'message': 'Course updated successfully'
    }, status=200)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsInstructor])
def delete_course(request, pk):
    try:
        course = Course.objects.get(id=pk, instructor=request.user)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    course.delete()
    return Response({
        'message': 'Course deleted successfully'
    }, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsInstructor])
def publish_course(request, pk):
    try:
        course = Course.objects.get(id=pk, instructor=request.user)
    except Course.DoesNotExist:
        return Response(
            {'error': 'Course not found'},
            status=404
        )

    course.status = 'published'
    course.save()

    return Response({
        'message': 'Course published successfully'
    }, status=200)

@api_view(['GET'])
def search_courses(request):
    query = request.GET.get('q', '')
    level = request.GET.get('level', '')
    category_id = request.GET.get('category', '')

    courses = Course.objects.filter(status='published')

    if query:
        courses = courses.filter(title__icontains=query)

    if level:
        courses = courses.filter(level=level)

    if category_id:
        courses = courses.filter(category_id=category_id)

    data = []
    for course in courses:
        data.append({
            'id': course.id,
            'title': course.title,
            'price': course.price,
            'level': course.level,
        })

    return Response(data, status=200)