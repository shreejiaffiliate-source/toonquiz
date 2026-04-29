from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now
from datetime import timedelta

# ==========================================
# NAYA MODEL: Category
# ==========================================
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='category_icons/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

# ==========================================
# PURAANE MODELS (Updated Safely)
# ==========================================

class Question(models.Model):
    DIFFICULTY_CHOICES = [
        ('KIDS', 'Kids'),
        ('EASY', 'Easy'),
        ('MEDIUM', 'Medium'),
        ('HARD', 'Hard'),
    ]

    text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_option = models.CharField(max_length=1) 
    is_active = models.BooleanField(default=True)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
        
    category_model = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='questions')

    def __str__(self):
        return f"[{self.difficulty}] {self.text[:30]}"

class ToonChallenge(models.Model):
    toon_name = models.CharField(max_length=100) 
    full_image = models.ImageField(upload_to='toons/full/') 
    silhouette_image = models.ImageField(upload_to='toons/silhouettes/') 
    cheer_image = models.ImageField(upload_to='toons/cheer/', null=True, blank=True)
    crying_image = models.ImageField(upload_to='toons/crying/', null=True, blank=True)

    def __str__(self):
        return f"Challenge: {self.toon_name}"
    
class Expert(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='experts/')
    short_description = models.CharField(max_length=200, default="I can help with questions about cartoon logic!")

    def __str__(self):
        return self.name
    
class HomeVideo(models.Model):
    title = models.CharField(max_length=100)
    video_file = models.FileField(upload_to='home_videos/')
    order = models.IntegerField(default=1, help_text="Lowest number comes first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} (Order: {self.order})"

# ==========================================
# AUTH & PROFILE MODELS
# ==========================================

class OTPRecord(models.Model):
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_valid(self):
        return now() <= self.created_at + timedelta(minutes=10)

class PlayerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_earnings = models.BigIntegerField(default=0)
    current_balance = models.BigIntegerField(default=0) 
    game_iq = models.IntegerField(default=100)
    total_attempted = models.IntegerField(default=0)
    total_correct = models.IntegerField(default=0)
    
    hearts = models.IntegerField(default=3)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    current_streak = models.IntegerField(default=1) 
    last_claim_time = models.DateTimeField(null=True, blank=True) 

    # --- Global Achievements Track Karne Ke Liye ---
    times_10k_crossed = models.IntegerField(default=0)
    times_320k_crossed = models.IntegerField(default=0)
    times_7cr_crossed = models.IntegerField(default=0)

    last_active = models.DateTimeField(auto_now=True, null=True, blank=True)
    
    # 2. ADAPTIVE
    adaptive_games_played = models.IntegerField(default=0)
    adaptive_times_10k = models.IntegerField(default=0)
    adaptive_times_320k = models.IntegerField(default=0)
    adaptive_times_7cr = models.IntegerField(default=0)
    adaptive_times_7cr_no_life = models.IntegerField(default=0)
    adaptive_claimed_tiers = models.JSONField(default=dict, blank=True) # Kaun se level claim ho gaye uski list

    # 2. EASY
    easy_games_played = models.IntegerField(default=0)
    easy_times_10k = models.IntegerField(default=0)
    easy_times_320k = models.IntegerField(default=0)
    easy_times_7cr = models.IntegerField(default=0)
    easy_times_7cr_no_life = models.IntegerField(default=0)
    easy_claimed_tiers = models.JSONField(default=dict, blank=True) 

    # 3. MEDIUM
    medium_games_played = models.IntegerField(default=0)
    medium_times_10k = models.IntegerField(default=0)
    medium_times_320k = models.IntegerField(default=0)
    medium_times_7cr = models.IntegerField(default=0)
    medium_times_7cr_no_life = models.IntegerField(default=0)
    medium_claimed_tiers = models.JSONField(default=dict, blank=True) 

    # 4. HARD
    hard_games_played = models.IntegerField(default=0)
    hard_times_10k = models.IntegerField(default=0)
    hard_times_320k = models.IntegerField(default=0)
    hard_times_7cr = models.IntegerField(default=0)
    hard_times_7cr_no_life = models.IntegerField(default=0)
    hard_claimed_tiers = models.JSONField(default=dict, blank=True)
    
    @property
    def correct_percentage(self):
        if self.total_attempted > 0:
            return int((self.total_correct / self.total_attempted) * 100)
        return 0

    def __str__(self):
        return f"{self.user.first_name}'s Profile"

class EventProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='event_progress')
    category_name = models.CharField(max_length=255)
    stars = models.IntegerField(default=0)
    current_question_index = models.IntegerField(default=0)
    current_score = models.IntegerField(default=0)
    is_completed = models.BooleanField(default=False)

    used_5050 = models.BooleanField(default=False)
    used_poll = models.BooleanField(default=False)
    used_expert = models.BooleanField(default=False)
    used_flip = models.BooleanField(default=False)
    last_played = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'category_name') 

    def __str__(self):
        return f"{self.user.username} - {self.category_name}: {self.stars} Stars"
    
class ChallengeType(models.Model):
    name = models.CharField(max_length=100, help_text="e.g., Play 5 Games")
    code = models.CharField(max_length=50, unique=True, help_text="Backend logic ke liye (e.g., games_played, times_10k)")

    def __str__(self):
        return self.name
    
class DailyChallenge(models.Model):
    
    # Date ki jagah Order laga diya
    order = models.IntegerField(unique=True, help_text="Sequence order (1, 2, 3...)")
    title = models.CharField(max_length=100)
    challenge_type = models.ForeignKey(ChallengeType, on_delete=models.CASCADE, related_name="challenges")   
    target_value = models.IntegerField(default=1)
    reward_hearts = models.IntegerField(default=1)
    
    class Meta:
        ordering = ['order']
        
    def __str__(self):
        return f"Order {self.order} - {self.title}"

class PlayerDailyProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    challenge = models.ForeignKey(DailyChallenge, on_delete=models.CASCADE)
    date = models.DateField(default=now)
    current_progress = models.IntegerField(default=0)
    is_claimed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'date')

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title} ({self.current_progress}/{self.challenge.target_value})" 

class VirtualItem(models.Model):
    CLASS_TIERS = [
        ('Middle class', 'Middle class'),
        ('Affluent Individual', 'Affluent Individual'),
        ('Millionaire', 'Millionaire'),
        ('Billionaire', 'Billionaire'),
    ]
    
    name = models.CharField(max_length=100)
    tier = models.CharField(max_length=50, choices=CLASS_TIERS)
    price = models.BigIntegerField(default=0)
    image = models.ImageField(upload_to='virtual_items/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=1, help_text="Order within the tier")

    class Meta:
        ordering = ['tier', 'order']

    def __str__(self):
        return f"{self.name} - {self.tier} (₹{self.price})"

class PlayerInventory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inventory')
    item = models.ForeignKey(VirtualItem, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'item') # Ek player ek item sirf ek baar khareed sakta hai

    def __str__(self):
        return f"{self.user.username} owns {self.item.name}"