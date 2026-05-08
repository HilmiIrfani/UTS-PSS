import os
import django
import csv
import json
from random import randint

# setup django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'simplelms.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Course, CourseMember, CourseContent, Comment

# Folder path untuk file JSON
filepath = 'csv_data/'

# =========================
# IMPORT USER
# =========================
with open('csv_data/user-data.csv') as file:
    reader = csv.DictReader(file)
    for i, row in enumerate(reader):
        if not User.objects.filter(username=row['username']).exists():
            User.objects.create_user(
                id=i+1,
                username=row['username'],
                password=row['password'],
                email=row['email']
            )

# =========================
# IMPORT COURSE
# =========================
with open('csv_data/course-data.csv') as file:
    reader = csv.DictReader(file)
    for i, row in enumerate(reader):
        if not Course.objects.filter(id=i+1).exists():
            Course.objects.create(
                id=i+1,
                name=row['name'],
                description=row['description'],
                price=row['price'],
                teacher=User.objects.get(id=int(row['teacher']))
            )

# =========================
# IMPORT MEMBER
# =========================
with open('csv_data/member-data.csv') as file:
    reader = csv.DictReader(file)
    for i, row in enumerate(reader):
        if not CourseMember.objects.filter(id=i+1).exists():
            CourseMember.objects.create(
                id=i+1,
                course_id=Course.objects.get(id=int(row['course_id'])),
                user_id=User.objects.get(id=int(row['user_id'])),
                roles=row['roles']
            )

# =========================
# IMPORT COURSE CONTENT
# =========================
with open(filepath + 'contents.json') as jsonfile:
    contents_data = json.load(jsonfile)
    obj_create = []
    for num, row in enumerate(contents_data):
        if not CourseContent.objects.filter(pk=num+1).exists():
            obj_create.append(CourseContent(
                id=num+1,
                course_id=Course.objects.get(pk=int(row['course_id'])),
                video_url=row['video_url'],
                name=row['name'],
                description=row['description']
            ))
    CourseContent.objects.bulk_create(obj_create)

# =========================
# IMPORT COMMENTS
# =========================
with open(filepath + 'comments.json') as jsonfile:
    comments_data = json.load(jsonfile)
    obj_create = []
    for num, row in enumerate(comments_data):
        # Logika randint jika user_id > 50 sesuai gambar
        user_id_val = int(row['user_id'])
        if user_id_val > 50:
            user_id_val = randint(5, 40)
            
        if not Comment.objects.filter(pk=num+1).exists():
            obj_create.append(Comment(
                id=num+1,
                content_id=CourseContent.objects.get(pk=int(row['content_id'])),
                user_id=User.objects.get(pk=user_id_val),
                comment=row['comment']
            ))
    Comment.objects.bulk_create(obj_create)

print("IMPORT SUCCESS")