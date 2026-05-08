from django.db import models
from django.contrib.auth.models import User

# COURSE
class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(default='-')
    price = models.IntegerField()
    image = models.CharField(max_length=200, null=True, blank=True)
    teacher = models.ForeignKey(User, on_delete=models.RESTRICT)

    def __str__(self):
        return f"{self.name} : {self.price}"

    class Meta:
        verbose_name = "Mata Kuliah"
        verbose_name_plural = "Mata Kuliah"


# COURSE MEMBER
ROLE_OPTIONS = [
    ('std', 'Student'),
    ('ast', 'Assistant'),
]

class CourseMember(models.Model):
    course = models.ForeignKey(Course, on_delete=models.RESTRICT)
    user = models.ForeignKey(User, on_delete=models.RESTRICT)
    role = models.CharField(max_length=3, choices=ROLE_OPTIONS, default='std')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.course} - {self.user}"

    class Meta:
        verbose_name = "Subscriber Matkul"
        verbose_name_plural = "Subscriber Matkul"


# COURSE CONTENT
class CourseContent(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(default='-')
    video_url = models.CharField(max_length=200, null=True, blank=True)
    file_attachment = models.FileField(null=True, blank=True)

    course = models.ForeignKey(Course, on_delete=models.RESTRICT)
    parent = models.ForeignKey(
        'self',
        on_delete=models.RESTRICT,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.course}] {self.name}"

    class Meta:
        verbose_name = "Konten Matkul"
        verbose_name_plural = "Konten Matkul"


# COMMENT
class Comment(models.Model):
    content = models.ForeignKey(CourseContent, on_delete=models.CASCADE)
    member = models.ForeignKey(CourseMember, on_delete=models.CASCADE)
    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment[:30]

    class Meta:
        verbose_name = "Komentar"
        verbose_name_plural = "Komentar"