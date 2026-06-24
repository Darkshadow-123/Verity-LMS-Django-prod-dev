from rest_framework import status

from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
)

from rest_framework_simplejwt.tokens import (
    RefreshToken
)

from rest_framework_simplejwt.exceptions import (
    TokenError
)

from .serializers import (
    RegisterSerializer,
    UserSerializer,
    UserUpdateSerializer,
)

## Register View

class RegisterView(APIView):
    """
    Public registration endpoint
    """

    permission_classes = [
        AllowAny
    ]

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user = serializer.save()

        refresh = (
            RefreshToken.for_user(user)
        )

        return Response(
            {
                "message":
                "Registration successful",

                "user":
                UserSerializer(user).data,

                "refresh":
                str(refresh),

                "access":
                str(
                    refresh.access_token
                ),
            },
            status=status.HTTP_201_CREATED
        )
    
##profile view

class ProfileView(APIView):
    """
    Current logged-in user
    """

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        serializer = UserSerializer(
            request.user
        )

        return Response(
            serializer.data
        )

    def patch(self, request):

        serializer = (
            UserUpdateSerializer(
                request.user,
                data=request.data,
                partial=True
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(
            serializer.data
        )
    
## Logout View

class LogoutView(APIView):
    """
    JWT logout using refresh token blacklist
    """

    permission_classes = [
        IsAuthenticated
    ]

    def post(self, request):

        try:

            refresh_token = (
                request.data.get(
                    "refresh"
                )
            )

            token = RefreshToken(
                refresh_token
            )

            token.blacklist()

            return Response(
                {
                    "message":
                    "Logged out successfully"
                }
            )

        except TokenError:

            return Response(
                {
                    "error":
                    "Invalid refresh token"
                },
                status=status.HTTP_400_BAD_REQUEST
            )