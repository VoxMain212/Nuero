from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserProfile, Contact, Product, Build, FAQS
from .models import Motherboard, Case, CPU, GPU, PSU, RAM
from import_export import resources
from import_export.admin import ExportActionModelAdmin

class ContactResource(resources.ModelResource):
    class Meta:
        model = Contact
        fields = ('id', 'name', 'email', 'content')
        export_order = ('id', 'name', 'email', 'content')

@admin.register(Contact)
class ContactAdmin(ExportActionModelAdmin):
    resource_class = ContactResource
    list_display = ('name', 'email', 'content')

admin.site.register(Product)
admin.site.register(FAQS)
admin.site.register(Build)
admin.site.register(Motherboard)
admin.site.register(Case)
admin.site.register(CPU)
admin.site.register(GPU)
admin.site.register(PSU)
admin.site.register(RAM)
admin.site.register(UserProfile)

# Register your models here.
