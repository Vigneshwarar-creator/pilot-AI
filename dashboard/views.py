from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from datetime import datetime, timedelta


@login_required
def dashboard_index(request):
    """
    Main dashboard view for displaying personalized student dashboard.
    Provides welcome data, task tracking, streaks, progress metrics, and dummy data.
    """
    profile = getattr(request.user, "student_profile", None)
    
    # Calculate completion percentages (from profile model)
    profile_completion = profile.completion_percentage() if profile else 0
    
    # Placeholder data for dashboard widgets
    today_tasks = {
        "total": 8,
        "completed": 5,
        "remaining": 3,
    }
    
    current_streak = {
        "daily": 12,  # days
        "weekly": 6,  # weeks
        "best_streak": 28,  # days
    }
    
    skill_progress = {
        "python": 75,
        "dsa": 60,
        "system_design": 45,
    }
    
    placement_readiness = {
        "score": 68,  # out of 100
        "level": "Good",
    }
    
    # Progress sections with dummy data
    progress_sections = {
        "profile": profile_completion,
        "roadmap": 42,  # Placeholder
        "assessment": 35,  # Placeholder
        "coding": 58,  # Placeholder
        "overall": int((profile_completion + 42 + 35 + 58) / 4),
    }
    
    # Recent notifications (dummy data)
    recent_notifications = [
        {
            "id": 1,
            "title": "Profile Updated",
            "message": "Your profile is now 95% complete.",
            "type": "success",
            "time": "2 hours ago",
        },
        {
            "id": 2,
            "title": "New Assessment Available",
            "message": "DSA Fundamentals assessment is now open.",
            "type": "info",
            "time": "1 day ago",
        },
        {
            "id": 3,
            "title": "Streak Milestone!",
            "message": "You've reached a 10-day coding streak!",
            "type": "warning",
            "time": "2 days ago",
        },
        {
            "id": 4,
            "title": "Roadmap Checkpoint",
            "message": "Complete the Week 3 modules to stay on track.",
            "type": "warning",
            "time": "3 days ago",
        },
        {
            "id": 5,
            "title": "Achievement Unlocked",
            "message": "You've earned the 'First 100' badge!",
            "type": "success",
            "time": "1 week ago",
        },
    ]
    
    # Recent activity (dummy data)
    recent_activity = [
        {
            "id": 1,
            "action": "Completed Profile",
            "description": "Updated profile information and resume",
            "time": "2 hours ago",
            "icon": "fa-check-circle",
        },
        {
            "id": 2,
            "action": "Started Assessment",
            "description": "Began DSA Fundamentals quiz",
            "time": "5 hours ago",
            "icon": "fa-play-circle",
        },
        {
            "id": 3,
            "action": "Finished Today's Task",
            "description": "Solved 3 coding problems",
            "time": "1 day ago",
            "icon": "fa-trophy",
        },
        {
            "id": 4,
            "action": "Updated Resume",
            "description": "Added project experience",
            "time": "2 days ago",
            "icon": "fa-file-pen",
        },
        {
            "id": 5,
            "action": "Completed Module",
            "description": "Finished Week 2 of Python Basics",
            "time": "3 days ago",
            "icon": "fa-graduation-cap",
        },
    ]
    
    # Quick action buttons
    quick_actions = [
        {
            "id": 1,
            "label": "Start Assessment",
            "icon": "fa-clipboard-check",
            "url": "#",  # Will be linked to assessment module
            "color": "primary",
        },
        {
            "id": 2,
            "label": "Continue Roadmap",
            "icon": "fa-road",
            "url": "#",  # Will be linked to roadmap module
            "color": "info",
        },
        {
            "id": 3,
            "label": "Ask AI Mentor",
            "icon": "fa-robot",
            "url": "#",  # Will be linked to AI mentor
            "color": "success",
        },
        {
            "id": 4,
            "label": "Practice Coding",
            "icon": "fa-code",
            "url": "#",  # Will be linked to coding module
            "color": "warning",
        },
        {
            "id": 5,
            "label": "Edit Profile",
            "icon": "fa-user-pen",
            "url": "profiles:edit_profile",
            "color": "secondary",
        },
    ]
    
    # Chart data (dummy)
    chart_data = {
        "weekly_hours": {
            "labels": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "data": [2, 3, 2.5, 4, 3.5, 5, 3],
        },
        "skill_growth": {
            "labels": ["Python", "DSA", "Web Dev", "System Design", "Database"],
            "data": [75, 60, 55, 45, 50],
        },
        "assessment_scores": {
            "labels": ["Week 1", "Week 2", "Week 3", "Week 4", "Week 5"],
            "data": [65, 72, 68, 75, 78],
        },
    }
    
    context = {
        "profile": profile,
        "student_name": profile.full_name if profile else request.user.email,
        "dream_role": profile.dream_role if profile else "Not Set",
        "current_year": profile.current_year if profile else "Not Set",
        "profile_completion": profile_completion,
        "today_tasks": today_tasks,
        "current_streak": current_streak,
        "skill_progress": skill_progress,
        "placement_readiness": placement_readiness,
        "progress_sections": progress_sections,
        "recent_notifications": recent_notifications,
        "recent_activity": recent_activity,
        "quick_actions": quick_actions,
        "chart_data": chart_data,
    }
    
    return render(request, "dashboard/index.html", context)
