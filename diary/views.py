from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, CreateView, DetailView, DeleteView
from django.urls import reverse_lazy
from .forms import DiaryPostForm, CommentForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import DiaryPost, DiaryComment
from datetime import datetime
import calendar
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import DiaryPost, Like

class IndexView(ListView):
    template_name = 'index.html'
    queryset = DiaryPost.objects.order_by('-posted_at')
    paginate_by = 9

class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 9
    
    def get_queryset(self):
        category_id = self.kwargs['category']
        categories = DiaryPost.objects.filter(category=category_id).order_by('-posted_at')
        return categories

@method_decorator(login_required, name='dispatch')
class CreateDiaryView(CreateView):
    form_class = DiaryPostForm
    template_name = "post_diary.html"
    success_url = reverse_lazy('diary:post_done')
    
    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)
    
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'

class UserView(ListView):
    template_name = 'index.html'
    paginate_by = 9
    
    def get_queryset(self):
        user_id = self.kwargs['user']
        user_list = DiaryPost.objects.filter(user=user_id).order_by('-posted_at')
        return user_list
    
class DetailView(DetailView):
    template_name = 'detail.html'
    model = DiaryPost
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['comments'] = self.object.comments.all()
        return context

class MypageView(ListView):
    template_name = 'mypage.html'
    paginate_by = 9
    
    def get_queryset(self):
        queryset = DiaryPost.objects.filter(
            user=self.request.user).order_by('-posted_at')
        return queryset
        
class DiaryDeleteView(DeleteView):
    model = DiaryPost
    template_name = 'diary_delete.html'
    success_url = reverse_lazy('diary:mypage')
    
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)

@method_decorator(login_required, name='dispatch')
class CalendarView(TemplateView):
    template_name = 'calendar.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        year = int(self.request.GET.get('year', datetime.now().year))
        month = int(self.request.GET.get('month', datetime.now().month))
        
        cal = calendar.monthcalendar(year, month)
        
        posts = DiaryPost.objects.filter(
            user=self.request.user,
            posted_at__year=year,
            posted_at__month=month
        )
        
        posted_days = set(post.posted_at.day for post in posts)
        
        prev_month = month - 1 if month > 1 else 12
        prev_year = year if month > 1 else year - 1
        next_month = month + 1 if month < 12 else 1
        next_year = year if month < 12 else year + 1
        
        context['calendar'] = cal
        context['year'] = year
        context['month'] = month
        context['posted_days'] = posted_days
        context['prev_year'] = prev_year
        context['prev_month'] = prev_month
        context['next_year'] = next_year
        context['next_month'] = next_month
        
        return context

@method_decorator(login_required, name='dispatch')
class CommentCreateView(CreateView):
    model = DiaryComment
    form_class = CommentForm
    
    def form_valid(self, form):
        comment = form.save(commit=False)
        comment.diary_post = get_object_or_404(DiaryPost, pk=self.kwargs['pk'])
        comment.user = self.request.user
        comment.save()
        return redirect('diary:diary_detail', pk=self.kwargs['pk'])

@method_decorator(login_required, name='dispatch')
class CommentDeleteView(DeleteView):
    model = DiaryComment
    http_method_names = ['post']
    
    def get_success_url(self):
        return reverse_lazy('diary:diary_detail', kwargs={'pk': self.object.diary_post.pk})
    
    def get_queryset(self):
        return DiaryComment.objects.filter(user=self.request.user)
    
    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        success_url = self.get_success_url()
        self.object.delete()
        return HttpResponseRedirect(success_url)
    
@login_required
@require_POST
def like_toggle(request, pk):
    post = get_object_or_404(DiaryPost, pk=pk)
    Like.objects.create(
        diary_post=post,
        user=request.user
    )
    return redirect('diary:diary_detail', pk=pk)