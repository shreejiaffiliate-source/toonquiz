from rest_framework import serializers
from .models import Question, ToonChallenge, Expert, HomeVideo

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'

class ToonChallengeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ToonChallenge
        fields = ['id', 'toon_name', 'silhouette_image', 'full_image', 'cheer_image', 'crying_image']

class ExpertSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expert
        fields = ['id', 'name', 'image']

class HomeVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeVideo
        fields = ['id', 'title', 'video_file', 'order']