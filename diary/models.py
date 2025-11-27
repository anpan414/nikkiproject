from django.db import models
from accounts.models import CustomUser
from django.contrib.auth.models import User
from django.conf import settings

class Category(models.Model):
    title = models.CharField(
        verbose_name='カテゴリ',
        max_length=20
    )
    
    def __str__(self):
        return self.title

class DiaryPost(models.Model):  
    user = models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        on_delete=models.CASCADE
    )
    category = models.ForeignKey(
        Category,
        verbose_name='カテゴリ',
        on_delete=models.PROTECT
    )
    title = models.CharField(
        verbose_name='タイトル',
        max_length=200
    )
    content = models.TextField(  
        verbose_name='日記の内容',
    )
    image = models.ImageField(  
        verbose_name='画像',
        upload_to='diary_images',
        blank=True,
        null=True
    )
    posted_at = models.DateTimeField(
        verbose_name='投稿日時',
        auto_now_add=True
    )
    
    def __str__(self):
        return self.title
    
class DiaryComment(models.Model):
    diary_post = models.ForeignKey(
        DiaryPost,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    user = models.ForeignKey(
        'accounts.CustomUser',
        on_delete=models.CASCADE
    )
    content = models.TextField(verbose_name='コメント')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f'{self.user.username} - {self.content[:20]}'
    
class Like(models.Model):
    """いいねモデル"""
    diary_post = models.ForeignKey(
        'diary.DiaryPost',  # 既存のDiaryPostモデルを参照
        on_delete=models.CASCADE,
        related_name='likes'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  
        on_delete=models.CASCADE,
        related_name='diary_likes'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} likes {self.diary_post.title}"