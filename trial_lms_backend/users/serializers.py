from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """
    Read-only serializer used for:
    - Profile endpoint
    - User listing
    """

    school_name = serializers.CharField(
        source="school.school_name",
        read_only=True
    )

    class Meta:
        model = User

        fields = [
            "id",
            "email",
            "username",
            "role",
            "phone_number",
            "is_verified",
            "school",
            "school_name",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "is_verified",
            "created_at",
            "updated_at",
        ]


class RegisterSerializer(serializers.ModelSerializer):
    """
    User Registration Serializer
    """

    password = serializers.CharField(
        write_only=True,
        min_length=8,
        validators=[validate_password]
    )

    confirm_password = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = User

        fields = [
            "email",
            "username",
            "password",
            "confirm_password",
            "role",
            "phone_number",
            "school",
        ]

    def validate_email(self, value):

        if User.objects.filter(
            email__iexact=value
        ).exists():

            raise serializers.ValidationError(
                "Email already registered."
            )

        return value.lower()

    def validate(self, attrs):

        if attrs["password"] != attrs["confirm_password"]:

            raise serializers.ValidationError(
                {
                    "confirm_password":
                    "Passwords do not match."
                }
            )

        return attrs

    def create(self, validated_data):

        validated_data.pop(
            "confirm_password"
        )

        password = validated_data.pop(
            "password"
        )

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        return user


class UserUpdateSerializer(serializers.ModelSerializer):
    """
    Update Profile Serializer
    """

    class Meta:
        model = User

        fields = [
            "username",
            "phone_number",
        ]