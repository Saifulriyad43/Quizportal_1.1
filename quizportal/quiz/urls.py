from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("quiz/<int:quiz_id>/", views.quiz, name="quiz"),
    path("quiz/<int:quiz_id>/question/<int:question_no>/",views.question,name="question",),
    path("quiz/<int:quiz_id>/result/", views.result, name="result"),
    path("leaderboard/", views.leaderboard, name="leaderboard"),
]