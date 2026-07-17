import json
import subprocess
import sys
import tempfile
import os
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Category, Question, PracticeSession, UserAnswer, CategoryProgress


def _get_session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def dashboard(request):
    session_key = _get_session_key(request)
    categories = Category.objects.prefetch_related('questions').all()

    recent_sessions = PracticeSession.objects.filter(
        session_key=session_key, is_complete=True
    ).order_by('-completed_at')[:5]

    progress_qs = CategoryProgress.objects.filter(
        session_key=session_key
    ).select_related('category')

    strengths = [p for p in progress_qs if p.strength_label() == 'strength']
    weaknesses = [p for p in progress_qs if p.strength_label() == 'weakness']
    moderate = [p for p in progress_qs if p.strength_label() == 'moderate']

    total_sessions = PracticeSession.objects.filter(
        session_key=session_key, is_complete=True
    ).count()

    all_answers = UserAnswer.objects.filter(session__session_key=session_key)
    total_answered = all_answers.count()
    total_correct = all_answers.filter(is_correct=True).count()
    overall_accuracy = round((total_correct / total_answered) * 100, 1) if total_answered else 0

    tracks = [
        {'key': 'python', 'label': 'Python Developer', 'icon': 'fa-snake', 'color': '#3776ab'},
        {'key': 'django', 'label': 'Django Developer', 'icon': 'fa-globe', 'color': '#092e20'},
        {'key': 'general', 'label': 'Software Developer', 'icon': 'fa-laptop-code', 'color': '#6366f1'},
        {'key': 'algorithms', 'label': 'Algorithms & DSA', 'icon': 'fa-chart-simple', 'color': '#f59e0b'},
        {'key': 'codility', 'label': 'Codility Challenges', 'icon': 'fa-terminal', 'color': '#10b981'},
        {'key': 'mixed', 'label': 'Mixed / All Topics', 'icon': 'fa-shuffle', 'color': '#ec4899'},
    ]

    ctx = {
        'categories': categories,
        'recent_sessions': recent_sessions,
        'strengths': strengths,
        'weaknesses': weaknesses,
        'moderate': moderate,
        'total_sessions': total_sessions,
        'total_answered': total_answered,
        'overall_accuracy': overall_accuracy,
        'tracks': tracks,
    }
    return render(request, 'core/dashboard.html', ctx)


def start_session(request):
    if request.method == 'POST':
        track = request.POST.get('track', 'mixed')
        category_id = request.POST.get('category_id', '')
        session_key = _get_session_key(request)

        session = PracticeSession.objects.create(
            session_key=session_key,
            track=track,
            category_id=category_id if category_id else None,
        )

        if category_id:
            questions = Question.objects.filter(
                category_id=category_id, is_active=True
            ).order_by('difficulty', 'order')
        elif track == 'mixed':
            questions = Question.objects.filter(is_active=True).order_by('?')[:15]
        else:
            questions = Question.objects.filter(
                category__track=track, is_active=True
            ).order_by('difficulty', 'order')

        request.session[f'session_{session.id}_questions'] = list(
            questions.values_list('id', flat=True)
        )
        request.session[f'session_{session.id}_index'] = 0
        session.total_questions = questions.count()
        session.save()

        return redirect('quiz', session_id=session.id)
    return redirect('dashboard')


def quiz(request, session_id):
    session = get_object_or_404(PracticeSession, id=session_id)
    session_key = _get_session_key(request)

    if session.is_complete:
        return redirect('results', session_id=session.id)

    q_ids = request.session.get(f'session_{session.id}_questions', [])
    idx = request.session.get(f'session_{session.id}_index', 0)

    if idx >= len(q_ids):
        return redirect('complete_session', session_id=session.id)

    question = get_object_or_404(Question, id=q_ids[idx])

    ctx = {
        'session': session,
        'question': question,
        'question_num': idx + 1,
        'total': len(q_ids),
        'progress_pct': round((idx / len(q_ids)) * 100),
    }
    return render(request, 'core/quiz.html', ctx)


@require_POST
def submit_answer(request, session_id):
    session = get_object_or_404(PracticeSession, id=session_id)
    q_ids = request.session.get(f'session_{session.id}_questions', [])
    idx = request.session.get(f'session_{session.id}_index', 0)

    question = get_object_or_404(Question, id=q_ids[idx])

    user_answer = request.POST.get('answer', '').strip()
    time_taken = int(request.POST.get('time_taken', 0))

    is_correct = False
    code_output = ''

    if question.question_type == 'mcq':
        is_correct = (user_answer.lower() == question.correct_option.lower())
    elif question.question_type == 'written':
        self_graded = request.POST.get('self_graded', 'false') == 'true'
        is_correct = self_graded
    elif question.question_type == 'coding':
        code_output = request.POST.get('code_output', '')
        self_graded = request.POST.get('self_graded', 'false') == 'true'
        is_correct = self_graded

    ua = UserAnswer.objects.create(
        session=session,
        question=question,
        user_answer=user_answer,
        is_correct=is_correct,
        time_taken_seconds=time_taken,
        code_output=code_output,
    )

    cat_prog, _ = CategoryProgress.objects.get_or_create(
        session_key=session.session_key,
        category=question.category,
    )
    cat_prog.attempts += 1
    if is_correct:
        cat_prog.correct += 1
    cat_prog.last_attempted = timezone.now()
    cat_prog.save()

    if is_correct:
        session.correct += 1
        session.save()

    request.session[f'session_{session.id}_index'] = idx + 1

    if idx + 1 >= len(q_ids):
        return redirect('complete_session', session_id=session.id)
    return redirect('quiz', session_id=session.id)


def complete_session(request, session_id):
    session = get_object_or_404(PracticeSession, id=session_id)

    if not session.is_complete:
        session.is_complete = True
        session.completed_at = timezone.now()
        q_ids = request.session.get(f'session_{session.id}_questions', [])
        if not session.total_questions:
            session.total_questions = len(q_ids)
        session.save()

    return redirect('results', session_id=session.id)


def results(request, session_id):
    session = get_object_or_404(PracticeSession, id=session_id)
    answers = session.answers.select_related('question', 'question__category').all()

    session_key = _get_session_key(request)
    cat_progress = CategoryProgress.objects.filter(
        session_key=session_key
    ).select_related('category')

    strengths = [p for p in cat_progress if p.strength_label() == 'strength']
    weaknesses = [p for p in cat_progress if p.strength_label() == 'weakness']

    grade_colors = {
        'A+': '#10b981', 'A': '#10b981', 'A-': '#34d399',
        'B+': '#3b82f6', 'B': '#3b82f6', 'B-': '#60a5fa',
        'C+': '#f59e0b', 'C': '#f59e0b', 'C-': '#fbbf24',
        'D': '#f97316', 'F': '#ef4444',
    }

    ctx = {
        'session': session,
        'answers': answers,
        'strengths': strengths,
        'weaknesses': weaknesses,
        'grade_color': grade_colors.get(session.grade, '#6b7280'),
        'wrong_answers': [a for a in answers if not a.is_correct],
        'correct_answers': [a for a in answers if a.is_correct],
    }
    return render(request, 'core/results.html', ctx)


def run_code(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        data = json.loads(request.body)
        code = data.get('code', '')
    except (json.JSONDecodeError, KeyError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if len(code) > 5000:
        return JsonResponse({'error': 'Code too long (max 5000 chars)'}, status=400)

    BLOCKED = ['import os', 'import sys', 'import subprocess', 'open(',
               '__import__', 'exec(', 'eval(', 'compile(', 'globals()', 'locals()']
    for b in BLOCKED:
        if b in code:
            return JsonResponse({'error': f'Restricted: {b}'}, status=400)

    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            tmpfile = f.name

        result = subprocess.run(
            [sys.executable, tmpfile],
            capture_output=True, text=True, timeout=10
        )
        output = result.stdout + result.stderr
        return JsonResponse({'output': output[:3000]})
    except subprocess.TimeoutExpired:
        return JsonResponse({'output': 'Error: Code execution timed out (10s limit)'})
    except Exception as e:
        return JsonResponse({'output': f'Error: {str(e)}'})
    finally:
        try:
            os.unlink(tmpfile)
        except Exception:
            pass


def study_guide(request):
    track = request.GET.get('track', 'python')
    categories = Category.objects.filter(track=track).prefetch_related('questions')
    tracks = [
        {'key': 'python', 'label': 'Python'},
        {'key': 'django', 'label': 'Django'},
        {'key': 'general', 'label': 'General'},
        {'key': 'algorithms', 'label': 'Algorithms'},
        {'key': 'codility', 'label': 'Codility'},
    ]
    ctx = {'categories': categories, 'tracks': tracks, 'current_track': track}
    return render(request, 'core/study_guide.html', ctx)
