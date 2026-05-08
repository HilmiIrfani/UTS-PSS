import json
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.db.models import Avg, Max, Min, Count
from django.core import serializers
from .models import Course, CourseContent
from django.shortcuts import render


# INSERT USER
def insert_user(request):
    user, created = User.objects.get_or_create(
        username="hilmi",
        defaults={
            "email": "hilmi@gmail.com"
        }
    )
    
    if created:
        user.set_password("12345")
        user.save()
        return JsonResponse({"message": "user created"})
    else:
        return JsonResponse({"message": "user already exists (no action taken)"})


# SELECT ALL USER
def get_users(request):
    users = list(User.objects.values())
    return JsonResponse(users, safe=False, json_dumps_params={'indent': 2})


# SELECT BY ID
def get_user(request, id):
    user = User.objects.get(id=id)
    return JsonResponse({
        "username": user.username,
        "email": user.email
    }, json_dumps_params={'indent': 2})


# UPDATE USER
def update_user(request, id):
    user = User.objects.get(id=id)
    user.email = "updated@gmail.com"
    user.save()
    return JsonResponse({"message": "updated"})


# DELETE USER
def delete_user(request, id):
    User.objects.get(id=id).delete()
    return JsonResponse({"message": "deleted"})


# COURSES WITH TEACHER
def course_with_teacher(request):
    courses = list(Course.objects.values())
    return JsonResponse(courses, safe=False, json_dumps_params={'indent': 2})


# USER COURSES
def user_courses(request, id):
    # Mencari kursus melalui tabel relasi CourseMember
    courses = list(Course.objects.filter(coursemember__user_id=id).values())
    return JsonResponse(courses, safe=False, json_dumps_params={'indent': 2})


# --- FUNGSI STATISTIK KURSUS  ---
def coursestat(request):
    courses = Course.objects.all()
    stats = Course.objects.aggregate(
        max_price=Max('price'),
        min_price=Min('price'),
        avg_price=Avg('price')
    )
    cheapest = Course.objects.filter(price=stats['min_price'])
    expensive = Course.objects.filter(price=stats['max_price'])
    
    popular = Course.objects.annotate(member_count=Count('coursemember')).order_by('-member_count')[:5]
    unpopular = Course.objects.annotate(member_count=Count('coursemember')).order_by('member_count')[:5]
    
    result = {
        'course_count': courses.count(),
        'courses': stats,
        'cheapest': serializers.serialize('python', cheapest),
        'expensive': serializers.serialize('python', expensive),
        'popular': serializers.serialize('python', popular),
        'unpopular': serializers.serialize('python', unpopular)
    }
    return JsonResponse(result, safe=False, json_dumps_params={'indent': 2})


# --- FUNGSI DETAIL KURSUS ---
def courseDetail(request, course_id):
    course = Course.objects.annotate(
        member_count=Count('coursemember', distinct=True),
        content_count=Count('coursecontent', distinct=True),
        comment_count=Count('coursecontent__comment', distinct=True)
    ).get(pk=course_id)

    contents = CourseContent.objects.filter(course_id=course.id).annotate(
        count_comment=Count('comment')
    ).order_by('-count_comment')[:3]

    result = {
        "name": course.name,
        "description": course.description,
        "price": course.price,
        "member_count": course.member_count,
        "content_count": course.content_count,
        "teacher": {
            "username": course.teacher.username,
            "email": course.teacher.email,
            "fullname": course.teacher.first_name,
        },
        "comment_stat": {
            "comment_count": course.comment_count,
            "most_comment": [
                {
                    "name": content.name,
                    "comment_count": content.count_comment
                } for content in contents
            ]
        }
    }
    return JsonResponse(result, json_dumps_params={'indent': 2})


# --- FUNGSI USER STATS ---
def user_stats(request):
    # Filter non-admin dan hitung jumlah kursus (via CourseMember)
    users = User.objects.filter(is_staff=False).annotate(
        total_courses=Count('coursemember')
    )
    
    total_non_admin = users.count()
    users_with_courses = users.filter(total_courses__gt=0)
    users_without_courses = users.filter(total_courses=0)
    
    avg_courses = users.aggregate(avg=Avg('total_courses'))['avg'] or 0
    top_user_obj = users.order_by('-total_courses').first()

    result = {
        "total_non_admin_users": total_non_admin,
        "total_users_with_courses": users_with_courses.count(),
        "total_users_without_courses": users_without_courses.count(),
        "average_courses_per_user": avg_courses,
        "top_user": {
            "id": top_user_obj.id,
            "username": top_user_obj.username,
            "email": top_user_obj.email,
            "total_courses": top_user_obj.total_courses
        } if top_user_obj else None,
        "users_no_courses": [
            {"id": u.id, "username": u.username, "email": u.email} 
            for u in users_without_courses
        ]
    }
    return JsonResponse(result, json_dumps_params={'indent': 2})


# --- FUNGSI SIMPLE ---
def course_member_stat(request):
    data = {
        "total_courses": Course.objects.count(),
    }
    return JsonResponse(data, json_dumps_params={'indent': 2})

# --- FUNGSI INDEX ---
def index(request):
    return render(request, 'core/index.html')
