from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Habit, Habitlog
from datetime import date, timedelta

@login_required
def dashboard_page(request):
    if request.method == "POST":
        habit_name = request.POST.get('habitName')
        if habit_name:
            Habit.objects.create(habit_name=habit_name, user=request.user)
            return redirect('dash')
        
    habits = Habit.objects.filter(user=request.user)

    # Today
    today = date.today()
    completed_habits = Habitlog.objects.filter(
        date=today, is_completed=True, habit__user=request.user
    ).values_list('habit_id', flat=True)

    # Last 7 days for history
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]  # 7 days, oldest first

    # Prepare habit history
    habit_history = [] #this is for all habits with history for 7 days
    for habit in habits: #pick each habit from habits
        streak = 0
        history = []  #to store result of that one habit
        
        for i in range(0,7):
            check_day = today - timedelta(days=i)
            log = Habitlog.objects.filter(habit=habit, date=check_day, is_completed=True).first()
            if log:
                streak += 1
            else:
                break  # streak ends at first missed day
        
        for d in days:  #check each day
            log = Habitlog.objects.filter(habit=habit, date=d).first()
            if log and log.is_completed:
                history.append('✅')
            elif d < today and not log:
                history.append('❌')
            else:
                history.append('') #this for today, show button on UI
        habit_history.append({'habit': habit, 'history': history, 'streak':streak})

    return render(request, 'dashboard.html', {
        'habits': habits,
        'completed_habits': completed_habits,
        'habit_history': habit_history,
        'days': days,
        'user': request.user  # pass user to template
    })


@login_required
def complete_habit(request, id):
    habit = Habit.objects.get(id=id, user=request.user)
    today = date.today()

    log, created = Habitlog.objects.get_or_create(habit=habit, date=today)
    log.is_completed = True
    log.save()

    return redirect('dash')



@login_required
def delete_habit(request, id):
    if request.method == "POST":
        habit = get_object_or_404(Habit, id=id, user=request.user)
        habit.delete()  # Deletes habit and all associated Habitlog entries if on_delete=models.CASCADE
    return redirect('dash')