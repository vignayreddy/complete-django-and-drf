from django.contrib import admin
from .models import Employee,Department
# Register your models here.

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ["id",'full_name',"email","salary","designation","is_active"]
    list_filter=["manager"]
    search_fields = ["full_name","email"]
    list_editable = ["is_active","salary"]
    list_display_links=["full_name"]
    ordering=["-id"]
    
admin.site.register(Department)
admin.site.register(Employee,EmployeeAdmin)