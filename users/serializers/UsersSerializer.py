from django.contrib.auth.models import User

from rest_framework import serializers

class UsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password"]
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):
        username = validated_data["username"]
        password = validated_data["password"]

        user = User(username=username)
        user.set_password(password)  # 🔥 hashing
        user.save()

        return user

        