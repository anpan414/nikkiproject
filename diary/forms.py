from django.forms import ModelForm
from .models import DiaryPost
from .models import DiaryComment
from django import forms


class CommentForm(forms.ModelForm):
    class Meta:
        model = DiaryComment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'コメントを入力...'
            }),
        }

class DiaryPostForm(ModelForm):
    class Meta:
        model = DiaryPost
        fields =['category','title','content','image']