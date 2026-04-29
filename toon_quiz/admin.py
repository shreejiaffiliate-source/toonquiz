from django.contrib import admin
from .models import ChallengeType, HomeVideo, Question, ToonChallenge, Expert, PlayerProfile, EventProgress, Category, DailyChallenge, PlayerDailyProgress, VirtualItem, PlayerInventory

# --- Puraane sab models wैसे hi hain ---
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('name',)

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'difficulty', 'category_model')
    list_filter = ('difficulty', 'category_model')
    search_fields = ('text',)

class ToonChallengeAdmin(admin.ModelAdmin):
    list_display = ('id', 'toon_name', 'silhouette_image', 'full_image', 'cheer_image', 'crying_image')
    search_fields = ('toon_name',)

admin.site.register(ToonChallenge, ToonChallengeAdmin)

@admin.register(Expert)
class ExpertAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)

@admin.register(HomeVideo)
class HomeVideoAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'order', 'is_active')
    list_editable = ('order', 'is_active')

@admin.register(PlayerProfile)
class PlayerProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_earnings', 'current_balance', 'game_iq', 'hearts', 'correct_percentage') 
    search_fields = ('user__username', 'user__email')

@admin.register(EventProgress)
class EventProgressAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'category_name', 'stars', 'is_completed', 'current_question_index', 'current_score', 'last_played')
    list_filter = ('user','category_name',)


# ==========================================
# NAYA FIXED: Rotating Daily Challenge Admin
# ==========================================

@admin.register(ChallengeType)
class ChallengeTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code')
    search_fields = ('name', 'code')

@admin.register(DailyChallenge)
class DailyChallengeAdmin(admin.ModelAdmin):
    # Date hata kar Order laga diya
    list_display = ('id', 'order', 'title', 'challenge_type', 'target_value', 'reward_hearts')
    list_editable = ('order',)
    ordering = ('order',)
    list_filter = ('challenge_type',)
    search_fields = ('title',)

@admin.register(PlayerDailyProgress)
class PlayerDailyProgressAdmin(admin.ModelAdmin):
    # Ab filtering date ke hisaab se hogi
    list_display = ('id', 'user', 'date', 'challenge', 'current_progress', 'is_claimed')
    list_filter = ('is_claimed', 'date')
    search_fields = ('user__username', 'challenge__title')


@admin.register(VirtualItem)
class VirtualItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'tier', 'price', 'is_active', 'order')
    list_editable = ('price', 'is_active', 'order')
    list_filter = ('tier', 'is_active')
    search_fields = ('name',)

@admin.register(PlayerInventory)
class PlayerInventoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'item', 'purchased_at')
    list_filter = ('item__tier',)
    search_fields = ('user__username', 'item__name')