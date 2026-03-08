from django.contrib import admin
from .models import Post , Feedback


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at','created_by')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name','created_at','email','is_active')