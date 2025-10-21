from django import forms
from .models import Category, UserSubscription, AdminBroadcast

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class UserSubscriptionForm(forms.ModelForm):
    class Meta:
        model = UserSubscription
        fields = ['category']

class AdminBroadcastForm(forms.ModelForm):
    class Meta:
        model = AdminBroadcast
        fields = ['subject', 'message', 'recipients']
