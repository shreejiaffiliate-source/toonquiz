from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    ClaimTierRewardView, HomeVideoList, QuestionList, RandomToonChallengeList, 
    ExpertList, CategoryList,
    SendOTPView, VerifyAndRegisterView, LoginView, SyncPlayerDataView,
    GoogleLoginView, PasswordResetConfirmView, PasswordResetRequestView, PasswordResetVerifyView,
    LeaderboardView, AchievementsView, admin_dashboard, dashboard_login, dashboard_logout,
    admin_questions, edit_question, delete_question, admin_search_questions_api,
    DailyChallengeView, ClaimDailyChallengeView, StoreItemsView, PurchaseItemView,
    admin_players # --- YAHAN NAYA VIEW IMPORT KIYA HAI ---
)

urlpatterns = [

    path('', dashboard_login, name='home_redirect'),
    # Purane endpoints
    path('questions/', QuestionList.as_view(), name='question-list'),
    path('toon-challenges/', RandomToonChallengeList.as_view(), name='toon-challenges'),
    path('experts/', ExpertList.as_view(), name='expert-list'),
    path('home-videos/', HomeVideoList.as_view(), name='home-videos'),
    path('categories/', CategoryList.as_view(), name='category-list'),
    path('player/leaderboard/', LeaderboardView.as_view(), name='leaderboard'),
    path('player/achievements/', AchievementsView.as_view(), name='achievements'),
    path('store/items/', StoreItemsView.as_view(), name='store_items'),
    path('store/purchase/', PurchaseItemView.as_view(), name='purchase_item'),
    
    # Naye Auth Endpoints
    path('auth/send-otp/', SendOTPView.as_view(), name='send-otp'),
    path('auth/register/', VerifyAndRegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/google-login/', GoogleLoginView.as_view(), name='google-login'),
    path('auth/password-reset/request/', PasswordResetRequestView.as_view()),
    path('auth/password-reset/verify/', PasswordResetVerifyView.as_view()),
    path('auth/password-reset/confirm/', PasswordResetConfirmView.as_view()),
    path('player/sync/', SyncPlayerDataView.as_view(), name='sync-data'),
    path('player/claim-tier/', ClaimTierRewardView.as_view(), name='claim-tier'),

    # Admin Panel Routes
    path('panel/login/', dashboard_login, name='dashboard_login'),
    path('panel/logout/', dashboard_logout, name='dashboard_logout'),
    path('panel/dashboard/', admin_dashboard, name='admin_dashboard'),
    
    # --- YAHAN NAYA ROUTE ADD KIYA HAI PLAYERS KE LIYE ---
    path('panel/players/', admin_players, name='admin_players'), 
    
    path('dashboard/questions/', admin_questions, name='admin_questions'),
    path('dashboard/questions/edit/<int:q_id>/', edit_question, name='edit_question'),
    path('dashboard/questions/delete/<int:q_id>/', delete_question, name='delete_question'),
    path('dashboard/questions/api/search/', admin_search_questions_api, name='admin_search_questions_api'),
    path('player/daily-challenge/', DailyChallengeView.as_view(), name='daily-challenge'),
    path('player/daily-challenge/claim/', ClaimDailyChallengeView.as_view(), name='claim-daily-challenge'),
]