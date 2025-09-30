from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.models import User
from .models import UserProfile, Build, Product, Contact, FAQS
from .models import Motherboard, Case, CPU, GPU, RAM, PSU

class UserSerializer(serializers.ModelSerializer):
    is_staff_member = serializers.BooleanField(source='profile.is_staff_member', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_staff_member']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    is_staff_member = serializers.BooleanField(default=False, write_only=True)

    class Meta:
        model = User
        fields = ['email', 'first_name', 'password', 'is_staff_member']

    def create(self, validated_data):
        is_staff = validated_data.pop('is_staff_member')
        email = validated_data['email']
        user = User.objects.create_user(
            username=email,
            email=email,
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
        )
        # Создаём профиль вручную — без сигналов!
        UserProfile.objects.create(user=user, is_staff_member=is_staff)
        return user
    

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'


class FAQSSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQS
        fields = '__all__'


class MotherboardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Motherboard
        fields = '__all__'

class CPUSerializer(serializers.ModelSerializer):
    class Meta:
        model = CPU
        fields = '__all__'

class GPUSerializer(serializers.ModelSerializer):
    class Meta:
        model = GPU
        fields = '__all__'

class RAMSerializer(serializers.ModelSerializer):
    class Meta:
        model = RAM
        fields = '__all__'
    
class PSUSerializer(serializers.ModelSerializer):
    class Meta:
        model = PSU
        fields = '__all__'

class CaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Case
        fields = '__all__'
        

class BuildSerializer(serializers.ModelSerializer):
    motherboard = MotherboardSerializer(read_only=True)
    cpu = CPUSerializer(read_only=True)
    gpu = GPUSerializer(read_only=True)
    ram = RAMSerializer(read_only=True)
    psu = PSUSerializer(read_only=True)
    case = CaseSerializer(read_only=True)
    
    # 👇 Новое поле: все компоненты в одном объекте
    components = serializers.SerializerMethodField()

    class Meta:
        model = Build
        fields = '__all__'

    def get_components(self, obj):
        return {
            'motherboard': MotherboardSerializer(obj.motherboard).data if obj.motherboard else None,
            'cpu': CPUSerializer(obj.cpu).data if obj.cpu else None,
            'gpu': GPUSerializer(obj.gpu).data if obj.gpu else None,
            'ram': RAMSerializer(obj.ram).data if obj.ram else None,
            'psu': PSUSerializer(obj.psu).data if obj.psu else None,
            'case': CaseSerializer(obj.case).data if obj.case else None,
        }


class BuildWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Build
        fields = [
            'name',
            'motherboard',
            'cpu',
            'gpu',
            'ram',
            'psu',
            'case',
            'total_price'
        ]