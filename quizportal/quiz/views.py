from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LoginForm, RegistrationForm
from .models import Quiz, Question, User

def home(request):
    
    quizzes = Quiz.objects.all()
    
    context ={"quizzes": quizzes}
    return render(request, "home.html", context)


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()

            messages.success(request, "Registration successful.")
            return redirect("login")

        messages.error(request, "Please correct the errors.")

    else:
        form = RegistrationForm()
        
    context={"form": form}
    return render(request, "register.html", context)


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(username=username, password=password)

            if user:
                login(request, user)
                messages.success(request, "Login successful.")
                return redirect("home")

        messages.error(request, "Invalid username or password.")

    else:
        form = LoginForm()
        
    context={"form": form}
    return render(request, "login.html", context)


@login_required
def quiz(request, quiz_id):
    quiz_obj = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz_obj.questions.all()

    if not questions.exists():
        messages.error(request, "This quiz has no questions.")
        return redirect("home")

    request.session["quiz_id"] = quiz_obj.id
    request.session["score"] = 0

    context={"quiz": quiz_obj}
    return render(request, "quiz.html", context)


@login_required
def question(request, quiz_id, question_no):
    quiz_obj = get_object_or_404(Quiz, id=quiz_id)
    questions = list(quiz_obj.questions.all())

    if question_no > len(questions) or question_no < 1:
        return redirect("result", quiz_id=quiz_id)

    current_question = questions[question_no - 1]

    if request.method == "POST":
        answer = request.POST.get("answer")

        if not answer:
            messages.error(request, "Please select an answer.")
            return redirect("question", quiz_id=quiz_id, question_no=question_no)

        # Check answer and update session score.
        if int(answer) == current_question.correct_answer:
            request.session["score"] += 1

        if question_no == len(questions):
            score = request.session["score"]

            if score > request.user.best_score:
                request.user.best_score = score
                request.user.save()

            return redirect("result", quiz_id=quiz_id)

        return redirect(
            "question",
            quiz_id=quiz_id,
            question_no=question_no + 1
        )
    context= {
                "quiz": quiz_obj,
                "question": current_question,
                "question_no": question_no,
                "total": len(questions),
            }
    return render(request,"question.html",context)


@login_required
def result(request, quiz_id):
    quiz_obj = get_object_or_404(Quiz, id=quiz_id)
    total = quiz_obj.questions.count()
    score = request.session.get("score", 0)

    percentage = 0

    if total:
        percentage = round((score / total) * 100, 2)

    correct = score
    wrong = total - score

    messages.success(request, "Quiz completed successfully.")

    context ={
                "quiz": quiz_obj,
                "score": score,
                "total": total,
                "percentage": percentage,
                "correct": correct,
                "wrong": wrong,
            }
    return render(request,"result.html",context)


@login_required
def leaderboard(request):
    users = User.objects.filter(is_active=True).order_by("-best_score")[:5]

    return render(request,"leaderboard.html",{"users": users},)


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")