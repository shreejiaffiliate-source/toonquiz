from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# --- NAYA IMPORT: Redirect ke liye ---
from django.views.generic.base import RedirectView 

urlpatterns = [
    # Change 'py_site' to just 'site'
    path('admin/', admin.site.urls), 
    path('api/', include('toon_quiz.urls')),
    
    # --- NAYA FIXED LOGIC: Base URL ko redirect karna ---
    # Jab koi http://127.0.0.1:8000/ kholayga, toh yeh usko
    # automatically http://127.0.0.1:8000/api/panel/login/ par bhej dega
    path('', RedirectView.as_view(url='/api/panel/login/', permanent=False), name='home_redirect'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)