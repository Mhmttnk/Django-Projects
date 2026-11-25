from rest_framework.routers import DefaultRouter
from .views import CarViewSet, CityViewSet, BranchViewSet, RentalViewSet, RegisterView, CurrentUserView
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


router = DefaultRouter()
router.register(r'cars', CarViewSet, basename = 'car')
router.register(r'cities', CityViewSet, basename = 'city')
router.register(r'branches', BranchViewSet, basename = 'branch')
router.register(r'rentals', RentalViewSet, basename = 'rental')

schema_view = get_schema_view(
    openapi.Info(
        title="Car Rental API",
        default_version='v1',
    ),
    public=True,
)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', TokenObtainPairView.as_view(), name = 'token_obtain_pair'), 
    path('auth/refresh/', TokenRefreshView.as_view(), name = 'token_refresh'),
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('me/', CurrentUserView.as_view(), name='current-user'),
] 

# r'cities' --> api/cities endpoint'i
# basename --> url isimlerini oluştururken kullanılan prefix(city-list, city-detail....) 
# router.register --> ilgili istek gelince ilgili fonksiyona yönlendirme yapar
