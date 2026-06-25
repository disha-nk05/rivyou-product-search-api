from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):

    tags = serializers.SerializerMethodField()
    relevance_score = serializers.FloatField(read_only=True)
    rank_reason = serializers.CharField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "product_name",
            "product_description",
            "category",
            "tags",
            "relevance_score",
            "rank_reason",
        ]

    def get_tags(self, obj):
        return [tag.strip() for tag in obj.tags.split(",")]