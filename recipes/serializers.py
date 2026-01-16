from rest_framework import serializers
from .models import Recipe, Ingredient, Category, RecipeIngredient

class RecipeIngredientSerializer(serializers.ModelSerializer):
    ingredient_id = serializers.PrimaryKeyRelatedField(
        queryset=Ingredient.objects.all(), source='ingredient'
    )
    name = serializers.ReadOnlyField(source='ingredient.name')

    class Meta:
        model = RecipeIngredient
        fields = ['ingredient_id', 'name', 'quantity', 'unit']

class RecipeSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    ingredients = RecipeIngredientSerializer(source='recipeingredient_set', many=True)

    class Meta:
        model = Recipe
        fields = '__all__'

    def create(self, validated_data):
        # Extracts ingredients to handle the 'through' table manually
        ingredients_data = validated_data.pop('recipeingredient_set')
        recipe = Recipe.objects.create(**validated_data)
        
        for item in ingredients_data:
            RecipeIngredient.objects.create(recipe=recipe, **item)
        return recipe