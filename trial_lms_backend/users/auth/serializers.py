from rest_framework_simplejwt.serializers import (
    TokenObtainPairSerializer
)


class CustomTokenSerializer(
    TokenObtainPairSerializer
):

    @classmethod
    def get_token(cls, user):

        token = super().get_token(user)

        token["email"] = user.email
        token["role"] = user.role
        token["is_verified"] = user.is_verified

        return token

    def validate(self, attrs):

        data = super().validate(attrs)

        data["user"] = {
            "id": str(self.user.id),
            "email": self.user.email,
            "role": self.user.role,
        }

        return data