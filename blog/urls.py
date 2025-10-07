from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views import blogtemplateview, blogdetailview, commentview, register_view, CustomLogoutView, usercommentview, blogcreateview
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', blogtemplateview.as_view(), name='blog'),
    path('Create/',blogcreateview.as_view(), name='create_form'),
    path('details/<int:pk>', blogdetailview.as_view(), name='blog_detail'),
    path('submit_comment/', commentview.as_view(), name = 'comment_url'),
    path('comments/<int:blog_id>/', usercommentview.as_view(), name='blog_comments'),
    path('register/', register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(next_page='blog'), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)