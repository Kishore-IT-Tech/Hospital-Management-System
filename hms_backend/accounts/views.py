from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .serializers import UserSerializer, RegisterSerializer
from .permissions import IsAdmin
class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all(); serializer_class=RegisterSerializer; permission_classes=[AllowAny]
    def create(self,r,*a,**k):
        s=self.get_serializer(data=r.data); s.is_valid(raise_exception=True); u=s.save()
        from patients.models import Patient
        Patient.objects.get_or_create(user=u)
        return Response({'user':UserSerializer(u).data,'tokens':tokens(u)},status=status.HTTP_201_CREATED)
class LoginView(generics.GenericAPIView):
    permission_classes=[AllowAny]
    def post(self,r):
        try: u=User.objects.get(email=r.data.get('email',''))
        except User.DoesNotExist: return Response({'detail':'Invalid credentials.'},status=401)
        if not u.check_password(r.data.get('password','')): return Response({'detail':'Invalid credentials.'},status=401)
        return Response({'user':UserSerializer(u).data,'tokens':tokens(u)})
def tokens(u):
    t=RefreshToken.for_user(u); return {'access':str(t.access_token),'refresh':str(t)}
class UserViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all().order_by('-created_at'); serializer_class=UserSerializer; permission_classes=[IsAdmin]
