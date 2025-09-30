
from django.urls import path
from eyeapp.views import *

urlpatterns = [
  path('',LoginView.as_view(),name='login'),
  path('Complaint',ComplaintView.as_view(),name='complaint'),
  path('feedback',FeedbackView.as_view(),name='feedback'),
  path('approv',ApprovView.as_view(),name='approv'),
  path('reply',ReplyView.as_view(),name='reply'),
  path('home',HomeView.as_view(),name='Home')
]
