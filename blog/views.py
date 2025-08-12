from rest_framework import viewsets, generics
from rest_framework.permissions import BasePermission
from .models import Post, Comment, Category, Profile
from .serializers import PostSerializer, CommentSerializer, CategorySerializer, ProfileSerializer

# ---------------------------
# Custom Permissions
# ---------------------------
class CanManagePosts(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.username in ['fatma', 'samuel']

class CanManageComments(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.username in ['larry', 'fatma']

class CanManageCategories(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.username in ['samuel', 'lily']

class CanManageProfiles(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.username in ['lily', 'larry']

# ---------------------------
# Posts
# ---------------------------
class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [CanManagePosts]

class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [CanManagePosts]

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [CanManagePosts]

# ---------------------------
# Comments
# ---------------------------
class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [CanManageComments]

class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [CanManageComments]

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [CanManageComments]

# ---------------------------
# Categories
# ---------------------------
class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [CanManageCategories]

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [CanManageCategories]

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [CanManageCategories]

# ---------------------------
# Profiles
# ---------------------------
class ProfileListView(generics.ListCreateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [CanManageProfiles]

class ProfileDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [CanManageProfiles]

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [CanManageProfiles]
