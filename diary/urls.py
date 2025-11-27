from django.urls import path
from . import views

app_name = 'diary'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreateDiaryView.as_view(), name='post'),
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),
    path('diaries/<int:category>/', views.CategoryView.as_view(), name='diaries_cat'),
    path('user-list/<int:user>',views.UserView.as_view(),name='user_list'),
    path('diary-detail/<int:pk>',views.DetailView.as_view(),name='diary_detail'),
    path('mypage/', views.MypageView.as_view(),name='mypage'),
    path('diary/<int:pk>/delete/',views.DiaryDeleteView.as_view(),name='diary_delete'),
    path('calendar/', views.CalendarView.as_view(), name='calendar'),
    path('diary-detail/<int:pk>/comment/', views.CommentCreateView.as_view(), name='comment_create'),
    path('comment/<int:pk>/delete/', views.CommentDeleteView.as_view(), name='comment_delete'),
    path('like/<int:pk>/', views.like_toggle, name='like_toggle'),
]