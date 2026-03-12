from rest_framework import routers
from django.urls import path, include
from .views import (RegisterView,
                    LoginView,
                    LogoutView,
                    UserProfileViewSet,
                    FollowViewSet,
                    PostViewSet,
                    PostLikeViewSet,
                    CommentViewSet,
                    CommentLikeViewSet,
                    SavePostViewSet,
                    SavePostItemViewSet,
                    StoriaViewSet)

router = routers.DefaultRouter()
router.register(r'user', UserProfileViewSet, basename='user')
router.register(r'follow', FollowViewSet)
router.register(r'post', PostViewSet)
router.register(r'post_like', PostLikeViewSet)
router.register(r'comment', CommentViewSet)
router.register(r'comment_like', CommentLikeViewSet)
router.register(r'save_post', SavePostViewSet)
router.register(r'save_post_item', SavePostItemViewSet)
router.register(r'story', StoriaViewSet)


urlpatterns = [

    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
