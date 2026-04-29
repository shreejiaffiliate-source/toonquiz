from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.db.models import Count, Prefetch
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.core.mail import send_mail
from django.conf import settings
from django.utils.timezone import now
from django.core.files.base import ContentFile
import random
import base64
from django.utils.dateparse import parse_datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.http import JsonResponse

from django.db.models import Sum, Q
from django.contrib import messages
from datetime import timedelta

from .models import PlayerInventory, Question, ToonChallenge, Expert, HomeVideo, OTPRecord, PlayerProfile, EventProgress, User, Category, DailyChallenge, PlayerDailyProgress, VirtualItem
from .serializers import QuestionSerializer, ToonChallengeSerializer, ExpertSerializer, HomeVideoSerializer


class CategoryList(APIView):
    def get(self, request):
        categories = Category.objects.filter(is_active=True).annotate(
            question_count=Count('questions') 
        ).filter(question_count__gte=15) 
        
        data = []
        for cat in categories:
            data.append({
                "name": cat.name,
                "question_count": cat.question_count,
                "image": request.build_absolute_uri(cat.image.url) if cat.image else ""
            })
        return Response(data)

class QuestionList(generics.ListAPIView):
    serializer_class = QuestionSerializer

    def get_queryset(self):
        # Update last_active if user is authenticated
        if self.request.user.is_authenticated:
            PlayerProfile.objects.filter(user=self.request.user).update(last_active=now())

        difficulty = self.request.query_params.get('difficulty')
        category_name = self.request.query_params.get('category')
        
        if category_name:
            return Question.objects.filter(category_model__name=category_name).order_by('?')[:16]
        
        if difficulty and difficulty.upper() == 'ADAPTIVE':
            easy_qs = list(Question.objects.filter(difficulty='EASY').order_by('?')[:5])
            medium_qs = list(Question.objects.filter(difficulty='MEDIUM').order_by('?')[:5])
            hard_qs = list(Question.objects.filter(difficulty='HARD').order_by('?')[:6])
            return easy_qs + medium_qs + hard_qs
            
        elif difficulty:
            return Question.objects.filter(difficulty=difficulty.upper()).order_by('?')[:16]
            
        return Question.objects.all().order_by('?')[:16]

class RandomToonChallengeList(generics.ListAPIView):
    serializer_class = ToonChallengeSerializer
    def get_queryset(self):
        return ToonChallenge.objects.all().order_by('?')[:10]
    
class ExpertList(generics.ListAPIView):
    queryset = Expert.objects.all()
    serializer_class = ExpertSerializer

class HomeVideoList(generics.ListAPIView):
    serializer_class = HomeVideoSerializer
    def get_queryset(self):
        return HomeVideo.objects.filter(is_active=True).order_by('order')


class SendOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        username = request.data.get('username')

        if not email:
            return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        if username and User.objects.filter(username=username).exists():
            return Response({"error": "Username already taken! Please choose another."}, status=status.HTTP_400_BAD_REQUEST)
        
        if User.objects.filter(email=email).exists():
            return Response({"error": "Account with this email already exists"}, status=status.HTTP_400_BAD_REQUEST)
        
        otp = str(random.randint(100000, 999999))
        OTPRecord.objects.update_or_create(email=email, defaults={'otp': otp, 'created_at': now()})
        
        try:
            send_mail(
                'Your Toon Quiz OTP Code',
                f'Your 6-digit verification code is: {otp}. Valid for 10 minutes.',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )
            return Response({"message": "OTP sent successfully"}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": "Could not send email."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class VerifyAndRegisterView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        first_name = request.data.get('first_name')
        last_name = request.data.get('last_name', '')
        username = request.data.get('username')
        password = request.data.get('password')

        try:
            record = OTPRecord.objects.get(email=email, otp=otp)
            if not record.is_valid():
                return Response({"error": "OTP has expired"}, status=status.HTTP_400_BAD_REQUEST)
            
            if User.objects.filter(username=username).exists():
                return Response({"error": "Username already taken! Please choose another."}, status=status.HTTP_400_BAD_REQUEST)
            
            user = User.objects.create_user(
                username=username, email=email, password=password, 
                first_name=first_name, last_name=last_name
            )
            
            profile, _ = PlayerProfile.objects.get_or_create(user=user)
            profile.last_active = now()
            profile.save(update_fields=['last_active'])

            record.delete()

            refresh = RefreshToken.for_user(user)
            return Response({
                "message": "Account created successfully",
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            }, status=status.HTTP_201_CREATED)
            
        except OTPRecord.DoesNotExist:
            return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    def post(self, request):
        login_id = request.data.get('login_id')
        password = request.data.get('password')

        if not login_id or not password:
            return Response({"error": "Please enter both Email/Username and Password"}, status=status.HTTP_400_BAD_REQUEST)

        user = None
        if '@' in login_id:
            try: user = User.objects.get(email=login_id)
            except User.DoesNotExist: return Response({"error": "Email is Invalid"}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            try: user = User.objects.get(username=login_id)
            except User.DoesNotExist: return Response({"error": "Username is Invalid"}, status=status.HTTP_401_UNAUTHORIZED)

        if not user.check_password(password):
            return Response({"error": "Password is Incorrect"}, status=status.HTTP_401_UNAUTHORIZED)

        # Update last_active on login
        PlayerProfile.objects.filter(user=user).update(last_active=now())

        refresh = RefreshToken.for_user(user)
        return Response({
            "message": "Login successful", "access": str(refresh.access_token),
            "refresh": str(refresh), "name": user.first_name
        }, status=status.HTTP_200_OK)


class SyncPlayerDataView(APIView):
    permission_classes = [IsAuthenticated] 

    def get(self, request):
        # --- NAYA FIXED: Update last_active to track Live Players ---
        PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        profile, _ = PlayerProfile.objects.get_or_create(user=request.user)
        if profile.current_balance == 0 and profile.total_earnings > 0 and not PlayerInventory.objects.filter(user=request.user).exists():
            profile.current_balance = profile.total_earnings
        profile.save()
        
        events = EventProgress.objects.filter(user=request.user)
        event_states = {}
        for event in events:
            event_states[event.category_name] = {
                "stars": event.stars, "progress": event.current_question_index,
                "score": event.current_score, "is_completed": event.is_completed,
                "lifelines": {"used_5050": event.used_5050, "used_poll": event.used_poll, "used_expert": event.used_expert, "used_flip": event.used_flip}
            }

        return Response({
            "total_earnings": profile.total_earnings, 
            "current_balance": profile.current_balance, 
            "game_iq": profile.game_iq,
            "total_attempted": profile.total_attempted, 
            "total_correct": profile.total_correct,
            "correct_percentage": profile.correct_percentage, 
            "hearts": profile.hearts,
            "profile_picture": request.build_absolute_uri(profile.profile_picture.url) if profile.profile_picture else "",
            "current_streak": profile.current_streak,
            "last_claim_time": profile.last_claim_time.isoformat() if profile.last_claim_time else None,
            "event_states": event_states 
        })

    def post(self, request):
        # --- NAYA FIXED: Update last_active to track Live Players ---
        PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        profile, _ = PlayerProfile.objects.get_or_create(user=request.user)
        data = request.data
        earned = data.get('earned_money', 0)
        
        is_adaptive = data.get('is_adaptive', False)
        difficulty = data.get('difficulty', 'EASY').lower() 
        if difficulty == 'adaptive':
            is_adaptive = True
            
        used_any_lifeline = data.get('used_any_lifeline', False) 
        used_extra_life = data.get('used_extra_life', False) 
        
        today = now().date()
        progress_obj = PlayerDailyProgress.objects.filter(user=request.user, date=today).first()
        
        if progress_obj and not progress_obj.is_claimed:
            challenge = progress_obj.challenge
            if challenge.challenge_type.code == 'games_played':
                progress_obj.current_progress += 1
            elif earned:
                earned_int = int(earned)
                if challenge.challenge_type.code == 'times_10k' and earned_int >= 10000:
                    progress_obj.current_progress += 1
                elif challenge.challenge_type.code == 'times_320k' and earned_int >= 320000:
                    progress_obj.current_progress += 1
                elif challenge.challenge_type.code == 'times_7cr' and earned_int >= 70000000:
                    progress_obj.current_progress += 1
                elif challenge.challenge_type.code == 'play_hard' and difficulty == 'hard':
                    progress_obj.current_progress += 1
                elif challenge.challenge_type.code == 'no_lifeline' and not used_any_lifeline:
                    progress_obj.current_progress += 1
                elif challenge.challenge_type.code == 'hard_10k':
                    earned_int = int(earned) if earned else 0
                    if difficulty == 'hard' and earned_int >= 10000:
                        progress_obj.current_progress += 1

            progress_obj.save()
        
        if earned:
            earned_int = int(earned)
            profile.total_earnings += earned_int
            profile.current_balance += earned_int 
            
            if earned_int >= 10000:
                profile.times_10k_crossed += 1
            if earned_int >= 320000:
                profile.times_320k_crossed += 1
            if earned_int >= 70000000:
                profile.times_7cr_crossed += 1
                
            mode_prefix = 'adaptive' if is_adaptive else difficulty
            
            setattr(profile, f"{mode_prefix}_games_played", getattr(profile, f"{mode_prefix}_games_played", 0) + 1)
            
            if earned_int >= 10000:
                setattr(profile, f"{mode_prefix}_times_10k", getattr(profile, f"{mode_prefix}_times_10k", 0) + 1)
            if earned_int >= 320000:
                setattr(profile, f"{mode_prefix}_times_320k", getattr(profile, f"{mode_prefix}_times_320k", 0) + 1)
            if earned_int >= 70000000:
                setattr(profile, f"{mode_prefix}_times_7cr", getattr(profile, f"{mode_prefix}_times_7cr", 0) + 1)
                
                if not used_any_lifeline and not used_extra_life:
                    setattr(profile, f"{mode_prefix}_times_7cr_no_life", getattr(profile, f"{mode_prefix}_times_7cr_no_life", 0) + 1)

        attempted = data.get('attempted', 0)
        profile.total_attempted += int(attempted) if attempted else 0
        correct = data.get('correct', 0)
        profile.total_correct += int(correct) if correct else 0
        
        if profile.total_attempted > 0:
            percentage = (profile.total_correct / profile.total_attempted) * 100
            profile.game_iq = 100 + int(percentage // 2) + (profile.total_correct // 5)

        if 'hearts' in data: profile.hearts = int(data['hearts'])
        if 'current_streak' in data: profile.current_streak = int(data['current_streak'])
            
        if 'last_claim_time' in data:
            if data['last_claim_time']: 
                parsed_date = parse_datetime(data['last_claim_time'])
                if parsed_date: profile.last_claim_time = parsed_date
            else: profile.last_claim_time = None

        if 'profile_picture_base64' in data and data['profile_picture_base64']:
            try:
                img_data = base64.b64decode(data['profile_picture_base64'])
                file_name = f"profile_{request.user.id}.png"
                profile.profile_picture.save(file_name, ContentFile(img_data), save=False)
            except Exception as e: print(f"Image Decode Error: {e}")
                
        profile.save() 

        event_update = data.get('event_update')
        if event_update:
            cat_name = event_update.get('category_name')
            if cat_name:
                event, _ = EventProgress.objects.get_or_create(user=request.user, category_name=cat_name)
                if 'stars' in event_update and int(event_update['stars']) > event.stars: event.stars = int(event_update['stars'])
                if 'progress' in event_update: event.current_question_index = int(event_update['progress'])
                if 'score' in event_update: event.current_score = int(event_update['score'])
                if 'is_completed' in event_update: event.is_completed = bool(event_update['is_completed'])
                if 'lifelines' in event_update:
                    lifelines = event_update['lifelines']
                    if 'used_5050' in lifelines: event.used_5050 = bool(lifelines['used_5050'])
                    if 'used_poll' in lifelines: event.used_poll = bool(lifelines['used_poll'])
                    if 'used_expert' in lifelines: event.used_expert = bool(lifelines['used_expert'])
                    if 'used_flip' in lifelines: event.used_flip = bool(lifelines['used_flip'])
                event.save()

        return Response({"message": "Data synced successfully!"})
    
class GoogleLoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        first_name = request.data.get('first_name', '')
        last_name = request.data.get('last_name', '')

        if not email: return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

        is_new_user = False
        user = User.objects.filter(email=email).first()
        if not user:
            is_new_user = True
            base_username = first_name.lower().replace(" ", "")
            if not base_username: base_username = email.split('@')[0].lower().replace(" ", "")
            username = base_username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{counter:02d}"
                counter += 1
            auto_password = f"{base_username}@toonquiz"
            user = User.objects.create_user(username=username, email=email, password=auto_password, first_name=first_name, last_name=last_name)

            try:
                subject = 'Welcome to Toon Quiz!'
                message = f"Congratulations {first_name}, you have successfully logged in to Toon Quiz.\n\nYour Account Details:\nUsername: {username}\nPassword: {auto_password}\n\nKeep this information safe, and enjoy the game!"
                send_mail(subject, message, settings.EMAIL_HOST_USER, [email], fail_silently=False)
            except Exception as e: print(f"Google Welcome Email Error: {e}")

        profile, _ = PlayerProfile.objects.get_or_create(user=user)
        profile.last_active = now()
        profile.save(update_fields=['last_active'])

        refresh = RefreshToken.for_user(user)
        return Response({"message": "Google Login successful", "access": str(refresh.access_token), "refresh": str(refresh), "name": user.first_name, "is_new_user": is_new_user}, status=status.HTTP_200_OK)

class PasswordResetRequestView(APIView):
    def post(self, request):
        email = request.data.get('email')
        user = User.objects.filter(email=email).first()
        if not user: return Response({"error": "This email is not registered."}, status=status.HTTP_404_NOT_FOUND)
            
        otp = str(random.randint(100000, 999999))
        OTPRecord.objects.update_or_create(email=email, defaults={'otp': otp, 'created_at': now()})
        try:
            send_mail('Password Reset OTP', f'Your OTP for password reset is: {otp}. Valid for 10 minutes.', settings.EMAIL_HOST_USER, [email], fail_silently=False)
            return Response({"message": "OTP sent successfully"}, status=status.HTTP_200_OK)
        except: return Response({"error": "Failed to send email"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class PasswordResetVerifyView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        try:
            record = OTPRecord.objects.get(email=email, otp=otp)
            if not record.is_valid(): return Response({"error": "OTP has expired"}, status=status.HTTP_400_BAD_REQUEST)
            return Response({"message": "OTP verified"}, status=status.HTTP_200_OK)
        except OTPRecord.DoesNotExist: return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)

class PasswordResetConfirmView(APIView):
    def post(self, request):
        email = request.data.get('email')
        new_password = request.data.get('new_password')
        user = User.objects.filter(email=email).first()
        if user:
            user.set_password(new_password)
            user.save()
            OTPRecord.objects.filter(email=email).delete() 
            return Response({"message": "Password reset successful"}, status=status.HTTP_200_OK)
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
    
class LeaderboardView(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        profiles = PlayerProfile.objects.select_related('user').order_by('-total_earnings')
        top_players = []
        for idx, p in enumerate(profiles[:10]):
            top_players.append({
                "rank": idx + 1, "name": p.user.first_name if p.user and p.user.first_name else (p.user.username if p.user else "Player"),
                "score": p.total_earnings, "profile_picture": request.build_absolute_uri(p.profile_picture.url) if p.profile_picture else ""
            })
        user_rank = None
        if request.user.is_authenticated:
            for idx, p in enumerate(profiles):
                if p.user == request.user:
                    user_rank = {
                        "rank": idx + 1, "name": p.user.first_name if p.user.first_name else p.user.username,
                        "score": p.total_earnings, "profile_picture": request.build_absolute_uri(p.profile_picture.url) if p.profile_picture else ""
                    }
                    break
        return Response({"top_players": top_players, "user_rank": user_rank}, status=status.HTTP_200_OK)

class AchievementsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # --- NAYA FIXED: Update last_active on fetch ---
        PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        profile, _ = PlayerProfile.objects.get_or_create(user=request.user)
        events = EventProgress.objects.filter(user=request.user)

        completed_categories = 0
        category_stats = []

        for event in events:
            if event.is_completed or event.stars > 0:
                completed_categories += 1
                category_stats.append({
                    "category": event.category_name,
                    "stars": event.stars,
                    "score": event.current_score
                })

        return Response({
            "total_earnings": profile.total_earnings,
            "milestones": {
                "10k_crossed": profile.times_10k_crossed, 
                "320k_crossed": profile.times_320k_crossed,
                "7cr_crossed": profile.times_7cr_crossed,
            },
            "categories_completed_count": completed_categories,
            "category_details": category_stats,
            "game_iq": profile.game_iq,
            "total_correct": profile.total_correct,
            "adaptive_stats": {"games_played": profile.adaptive_games_played, "times_10k": profile.adaptive_times_10k, "times_320k": profile.adaptive_times_320k, "times_7cr": profile.adaptive_times_7cr, "times_7cr_no_life": profile.adaptive_times_7cr_no_life, "claimed_tiers": profile.adaptive_claimed_tiers if isinstance(profile.adaptive_claimed_tiers, dict) else {}},
            "easy_stats": {"games_played": profile.easy_games_played, "times_10k": profile.easy_times_10k, "times_320k": profile.easy_times_320k, "times_7cr": profile.easy_times_7cr, "times_7cr_no_life": profile.easy_times_7cr_no_life, "claimed_tiers": profile.easy_claimed_tiers if isinstance(profile.easy_claimed_tiers, dict) else {}},
            "medium_stats": {"games_played": profile.medium_games_played, "times_10k": profile.medium_times_10k, "times_320k": profile.medium_times_320k, "times_7cr": profile.medium_times_7cr, "times_7cr_no_life": profile.medium_times_7cr_no_life, "claimed_tiers": profile.medium_claimed_tiers if isinstance(profile.medium_claimed_tiers, dict) else {}},
            "hard_stats": {"games_played": profile.hard_games_played, "times_10k": profile.hard_times_10k, "times_320k": profile.hard_times_320k, "times_7cr": profile.hard_times_7cr, "times_7cr_no_life": profile.hard_times_7cr_no_life, "claimed_tiers": profile.hard_claimed_tiers if isinstance(profile.hard_claimed_tiers, dict) else {}},
        }, status=status.HTTP_200_OK)


class ClaimTierRewardView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        profile = PlayerProfile.objects.get(user=request.user)
        ach_type = request.data.get('achievement_type')
        tier = request.data.get('tier')
        mode = request.data.get('mode', 'adaptive').lower()

        if not ach_type or not tier: 
            return Response({"error": "Missing parameters"}, status=400)
        
        tier = int(tier)

        claimed_dict = getattr(profile, f"{mode}_claimed_tiers", {})
        if not isinstance(claimed_dict, dict): claimed_dict = {}

        current_claimed = claimed_dict.get(ach_type, 0)

        if tier <= current_claimed: return Response({"error": "Tier already claimed"}, status=400)
        if tier != current_claimed + 1: return Response({"error": "Claim previous tiers first"}, status=400)

        targets = {
            "games_played": [10, 25, 50, 100, 250],
            "times_10k": [5, 10, 25, 50, 100],
            "times_320k": [2, 5, 10, 25, 50],
            "times_7cr": [1, 2, 5, 10, 25],
            "times_7cr_no_life": [1, 2, 3, 5, 10],
        }

        rewards = {
            "easy": {
                "games_played": [1, 1, 2, 4, 8], "times_10k": [1, 1, 2, 4, 8], "times_320k": [1, 1, 2, 4, 8],
                "times_7cr": [2, 4, 6, 10, 15], "times_7cr_no_life": [4, 6, 10, 15, 20]
            },
            "medium": {
                "games_played": [1, 2, 3, 6, 10], "times_10k": [1, 2, 3, 6, 10], "times_320k": [1, 2, 3, 6, 10],
                "times_7cr": [3, 5, 8, 15, 20], "times_7cr_no_life": [6, 10, 15, 25, 35]
            },
            "adaptive": {
                "games_played": [2, 3, 5, 10, 15], "times_10k": [2, 3, 5, 10, 15], "times_320k": [2, 3, 5, 10, 15],
                "times_7cr": [5, 8, 12, 20, 30], "times_7cr_no_life": [10, 15, 25, 40, 50]
            },
            "hard": {
                "games_played": [3, 5, 8, 15, 25], "times_10k": [3, 5, 8, 15, 25], "times_320k": [3, 5, 8, 15, 25],
                "times_7cr": [8, 12, 18, 30, 45], "times_7cr_no_life": [15, 25, 40, 60, 75]
            }
        }

        if ach_type not in targets: return Response({"error": "Invalid achievement type"}, status=400)

        current_val = getattr(profile, f"{mode}_{ach_type}", 0)
        target = targets[ach_type][tier - 1]
        reward = rewards[mode][ach_type][tier - 1]

        if current_val >= target:
            profile.hearts += reward
            claimed_dict[ach_type] = tier
            setattr(profile, f"{mode}_claimed_tiers", claimed_dict)
            profile.save()
            return Response({"message": f"Tier {tier} claimed!", "hearts": profile.hearts}, status=200)
        else:
            return Response({"error": "Requirements not met"}, status=400)

class DailyChallengeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # --- NAYA FIXED: Update last_active on Home Screen load ---
        PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        today = now().date()
        total_challenges = DailyChallenge.objects.count()
        
        if total_challenges == 0:
            return Response({"error": "No daily challenges set by admin."}, status=status.HTTP_404_NOT_FOUND)

        day_of_year = today.toordinal()
        challenge_index = day_of_year % total_challenges
        
        challenge = DailyChallenge.objects.all().order_by('order')[challenge_index]

        progress_obj, _ = PlayerDailyProgress.objects.get_or_create(
            user=request.user, 
            date=today,
            defaults={'challenge': challenge}
        )

        return Response({
            "title": progress_obj.challenge.title,
            "target": progress_obj.challenge.target_value,
            "progress": progress_obj.current_progress,
            "reward": progress_obj.challenge.reward_hearts,
            "is_claimed": progress_obj.is_claimed
        }, status=status.HTTP_200_OK)

class ClaimDailyChallengeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        PlayerProfile.objects.filter(user=request.user).update(last_active=now())

        today = now().date()
        progress_obj = PlayerDailyProgress.objects.filter(user=request.user, date=today).first()
        
        if not progress_obj:
            return Response({"error": "No active challenge for today"}, status=status.HTTP_404_NOT_FOUND)

        if progress_obj.is_claimed:
            return Response({"error": "Already claimed"}, status=status.HTTP_400_BAD_REQUEST)

        if progress_obj.current_progress >= progress_obj.challenge.target_value:
            progress_obj.is_claimed = True
            progress_obj.save()

            profile = PlayerProfile.objects.get(user=request.user)
            profile.hearts += progress_obj.challenge.reward_hearts
            profile.save()

            return Response({"message": "Claimed successfully", "hearts": profile.hearts}, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Target not reached"}, status=status.HTTP_400_BAD_REQUEST)

def dashboard_login(request):
    if request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser): return redirect('admin_dashboard')
    error_msg = None
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None and (user.is_staff or user.is_superuser):
            login(request, user)
            return redirect('admin_dashboard')
        else: error_msg = "Invalid credentials or you don't have staff access."
    return render(request, 'dashboard/login.html', {'error': error_msg})

def dashboard_logout(request):
    logout(request)
    return redirect('dashboard_login')

@login_required(login_url='dashboard_login')
def admin_dashboard(request):
    if not (request.user.is_staff or request.user.is_superuser): return redirect('dashboard_login')

    if request.method == "POST":
        text, opt_a, opt_b, opt_c, opt_d, correct, diff, cat_id = request.POST.get("text"), request.POST.get("option_a"), request.POST.get("option_b"), request.POST.get("option_c"), request.POST.get("option_d"), request.POST.get("correct_option"), request.POST.get("difficulty"), request.POST.get("category_id")
        if all([text, opt_a, opt_b, opt_c, opt_d, correct, diff, cat_id]):
            try:
                selected_category = Category.objects.get(id=cat_id)
                Question.objects.create(text=text, option_a=opt_a, option_b=opt_b, option_c=opt_c, option_d=opt_d, correct_option=correct, difficulty=diff, category_model=selected_category)
                messages.success(request, f"Question added successfully in {selected_category.name}!")
            except Category.DoesNotExist: messages.error(request, "Invalid Category selected.")
            return redirect('admin_dashboard')
        else: messages.error(request, "Please fill all required fields.")

    total_users = User.objects.filter().count()
    active_users_today = PlayerProfile.objects.filter(last_active__date=now().date()).count()
    
    total_economy_dict = PlayerProfile.objects.aggregate(Sum('total_earnings'))
    total_economy = total_economy_dict['total_earnings__sum'] or 0
    
    top_players = PlayerProfile.objects.select_related('user').order_by('-total_earnings')[:10]
    recent_users = User.objects.filter(is_superuser=False).order_by('-date_joined')[:5]
    total_questions = Question.objects.count()
    categories = Category.objects.filter(is_active=True)
    
    # --- FIXED: Use last_active field and 5 mins threshold for live users ---
    live_users_count = PlayerProfile.objects.filter(last_active__gte=now() - timedelta(minutes=1)).count()

    context = {'total_users': total_users, 'active_users_today': active_users_today, 'live_users_count': live_users_count, 'total_economy': total_economy, 'top_players': top_players, 'recent_users': recent_users, 'total_questions': total_questions, 'categories': categories}
    return render(request, 'dashboard/index.html', context)


@login_required(login_url='dashboard_login')
def admin_players(request):
    if not (request.user.is_staff or request.user.is_superuser): return redirect('dashboard_login')

    all_players = PlayerProfile.objects.select_related('user').order_by('-total_earnings')
    
    context = {'all_players': all_players}
    return render(request, 'dashboard/players.html', context)


@login_required(login_url='dashboard_login')
def admin_questions(request):
    if not (request.user.is_staff or request.user.is_superuser): return redirect('dashboard_login')

    query = request.GET.get('q', '')
    if query:
        question_list = Question.objects.filter(Q(text__icontains=query) | Q(category_model__name__icontains=query)).order_by('-id')
    else:
        question_list = Question.objects.all().order_by('-id')

    paginator = Paginator(question_list, 20) 
    page_number = request.GET.get('page')
    questions = paginator.get_page(page_number)

    context = {'questions': questions, 'query': query}
    return render(request, 'dashboard/questions.html', context)

@login_required(login_url='dashboard_login')
def edit_question(request, q_id):
    if not (request.user.is_staff or request.user.is_superuser): return redirect('dashboard_login')
    
    question = get_object_or_404(Question, id=q_id)
    if request.method == "POST":
        question.text = request.POST.get("text")
        question.option_a = request.POST.get("option_a")
        question.option_b = request.POST.get("option_b")
        question.option_c = request.POST.get("option_c")
        question.option_d = request.POST.get("option_d")
        question.correct_option = request.POST.get("correct_option")
        question.difficulty = request.POST.get("difficulty")
        question.is_active = request.POST.get("is_active") == 'on'
        
        cat_id = request.POST.get("category_id")
        if cat_id:
            try:
                question.category_model = Category.objects.get(id=cat_id)
            except Category.DoesNotExist: pass
            
        question.save()
        messages.success(request, "Question updated successfully!")
        return redirect('admin_questions')

    categories = Category.objects.filter(is_active=True)
    return render(request, 'dashboard/edit_question.html', {'question': question, 'categories': categories})

@login_required(login_url='dashboard_login')
def delete_question(request, q_id):
    if not (request.user.is_staff or request.user.is_superuser): return redirect('dashboard_login')
    question = get_object_or_404(Question, id=q_id)
    question.delete()
    messages.success(request, "Question deleted successfully!")
    return redirect('admin_questions')

@login_required(login_url='dashboard_login')
def admin_search_questions_api(request):
    if not (request.user.is_staff or request.user.is_superuser): 
        return JsonResponse({"error": "Unauthorized"}, status=403)

    query = request.GET.get('q', '').strip()
    
    if query:
        questions = Question.objects.filter(
            Q(text__icontains=query) | 
            Q(category_model__name__icontains=query) |
            Q(difficulty__icontains=query)
        ).order_by('-id')[:20] 
    else:
        questions = Question.objects.all().order_by('-id')[:20]

    data = []
    for q in questions:
        data.append({
            "id": q.id,
            "text": q.text[:60] + "..." if len(q.text) > 60 else q.text,
            "category": q.category_model.name if q.category_model else "-",
            "difficulty": q.difficulty,
            "correct_option": q.correct_option,
            "is_active": q.is_active
        })

    return JsonResponse({"results": data})

class StoreItemsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        items = VirtualItem.objects.filter(is_active=True)
        owned_items = PlayerInventory.objects.filter(user=request.user).values_list('item_id', flat=True)
        
        store_data = {
            "Middle class": [],
            "Affluent Individual": [],
            "Millionaire": [],
            "Billionaire": []
        }
        
        for item in items:
            tier = item.tier
            if tier in store_data:
                store_data[tier].append({
                    "id": item.id,
                    "name": item.name,
                    "price": item.price,
                    "image": request.build_absolute_uri(item.image.url) if item.image else "",
                    "is_owned": item.id in owned_items
                })
                
        return Response(store_data, status=status.HTTP_200_OK)

class PurchaseItemView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        item_id = request.data.get('item_id')
        if not item_id:
            return Response({"error": "Item ID missing"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            item = VirtualItem.objects.get(id=item_id, is_active=True)
        except VirtualItem.DoesNotExist:
            return Response({"error": "Item not found or inactive"}, status=status.HTTP_404_NOT_FOUND)

        if PlayerInventory.objects.filter(user=request.user, item=item).exists():
            return Response({"error": "You already own this item!"}, status=status.HTTP_400_BAD_REQUEST)

        profile = PlayerProfile.objects.get(user=request.user)

        if profile.current_balance < item.price:
            return Response({"error": "Not enough finances!"}, status=status.HTTP_400_BAD_REQUEST)

        profile.current_balance -= item.price
        profile.save()
        
        PlayerInventory.objects.create(user=request.user, item=item)

        return Response({
            "message": f"Successfully purchased {item.name}!",
            "new_balance": profile.current_balance
        }, status=status.HTTP_200_OK)