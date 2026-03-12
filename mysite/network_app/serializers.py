from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import (UserProfile, Follow, Hashtag, Post,
    Content, PostLike, Comment, CommentLike,
    SavePost, SavePostItem, Storia)



class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileSerializer(serializers.ModelSerializer):
    followers = serializers.SerializerMethodField()
    following = serializers.SerializerMethodField()

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'user_image', 'bio', 'user_network', 'followers', 'following']

    def get_followers(self, obj):
        from .models import Follow
        qs = Follow.objects.filter(following=obj)
        return [{'follower_id': f.follower.id, 'follower_username': f.follower.username} for f in qs]

    def get_following(self, obj):
        from .models import Follow
        qs = Follow.objects.filter(follower=obj)
        return [{'following_id': f.following.id, 'following_username': f.following.username} for f in qs]


class FollowSerializer(serializers.ModelSerializer):
    follower = serializers.StringRelatedField(read_only=True)  # автоматтык түрдө request.user болот
    following = serializers.PrimaryKeyRelatedField(queryset=UserProfile.objects.all())

    class Meta:
        model = Follow
        fields = ['id', 'follower', 'following']

    def create(self, validated_data):
        user = self.context['request'].user
        following_user = validated_data['following']
        return Follow.objects.create(follower=user, following=following_user)


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = '__all__'



class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = '__all__'



class CommentLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)
    comment_likes = CommentLikeSerializer(source='commentlike_set', many=True, read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'post', 'user', 'text', 'created_date', 'comment_likes']



class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = '__all__'


class PostSerializer(serializers.ModelSerializer):
    hashtags = HashtagSerializer(many=True, read_only=True)
    people_tagged = UserProfileSerializer(many=True, read_only=True)
    content = ContentSerializer(source='content_set', many=True, read_only=True)
    comments = CommentSerializer(source='comment_set', many=True, read_only=True)
    likes = PostLikeSerializer(source='postlike_set', many=True, read_only=True)

    class Meta:
        model = Post
        fields = '__all__'



class SavePostItemSerializer(serializers.ModelSerializer):
    post = PostSerializer(read_only=True)

    class Meta:
        model = SavePostItem
        fields = '__all__'


class SavePostSerializer(serializers.ModelSerializer):
    items = SavePostItemSerializer(source='savepostitem_set', many=True, read_only=True)

    class Meta:
        model = SavePost
        fields = ['id', 'user', 'items']



class StoriaSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)

    class Meta:
        model = Storia
        fields = '__all__'