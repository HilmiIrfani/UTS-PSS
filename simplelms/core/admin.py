from django.contrib import admin
from .models import Course, CourseMember, CourseContent, Comment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('display_name_price',) 
    search_fields = ('name',)
    list_filter = ('teacher',)

    def display_name_price(self, obj):
        return f"{obj.name} : {obj.price}"
    
    # Memberi nama header kolom 
    display_name_price.short_description = 'MATA KULIAH'

@admin.register(CourseMember)
class CourseMemberAdmin(admin.ModelAdmin):
    list_display = ('course', 'user', 'role', 'created_at')
   

@admin.register(CourseContent)
class CourseContentAdmin(admin.ModelAdmin):
    list_display = ('name', 'course', 'created_at')
    

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('content', 'member', 'created_at') 
    search_fields = ('comment',)