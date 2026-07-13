from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from users.permissions import IsInstructor
from .models import Quiz, Question, Choice
from courses.models import Lesson


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsInstructor])
def create_quiz(request, lesson_id):
    try:
        lesson = Lesson.objects.get(id=lesson_id)
    except Lesson.DoesNotExist:
        return Response(
            {'error': 'Lesson not found'},
            status=404
        )

    quiz = Quiz.objects.create(
        lesson=lesson,
        title=request.data.get('title')
    )

    return Response({
        'message': 'Quiz created successfully',
        'quiz_id': quiz.id
    }, status=201)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsInstructor])
def add_question(request, quiz_id):
    try:
        quiz = Quiz.objects.get(id=quiz_id)
    except Quiz.DoesNotExist:
        return Response(
            {'error': 'Quiz not found'},
            status=404
        )

    question = Question.objects.create(
        quiz=quiz,
        text=request.data.get('text')
    )

    choices = request.data.get('choices', [])
    for choice in choices:
        Choice.objects.create(
            question=question,
            text=choice.get('text'),
            is_correct=choice.get('is_correct', False)
        )

    return Response({
        'message': 'Question added successfully',
        'question_id': question.id
    }, status=201)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_quiz(request, quiz_id):
    try:
        quiz = Quiz.objects.get(id=quiz_id)
    except Quiz.DoesNotExist:
        return Response(
            {'error': 'Quiz not found'},
            status=404
        )

    questions = []
    for question in quiz.questions.all():
        choices = []
        for choice in question.choices.all():
            choices.append({
                'id': choice.id,
                'text': choice.text,
            })
        questions.append({
            'id': question.id,
            'text': question.text,
            'choices': choices
        })

    return Response({
        'quiz_id': quiz.id,
        'title': quiz.title,
        'questions': questions
    }, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_quiz(request, quiz_id):
    try:
        quiz = Quiz.objects.get(id=quiz_id)
    except Quiz.DoesNotExist:
        return Response(
            {'error': 'Quiz not found'},
            status=404
        )

    answers = request.data.get('answers', [])
    correct = 0
    total = quiz.questions.count()

    for answer in answers:
        question_id = answer.get('question_id')
        choice_id = answer.get('choice_id')

        try:
            choice = Choice.objects.get(
                id=choice_id,
                question_id=question_id,
                is_correct=True
            )
            correct += 1
        except Choice.DoesNotExist:
            pass

    score = (correct / total * 100) if total > 0 else 0

    return Response({
        'total_questions': total,
        'correct_answers': correct,
        'score': f"{score:.1f}%"
    }, status=200)