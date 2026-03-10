from rest_framework.permissions import BasePermission

from quiz_app.models import User, ProgrammingLanguage

class IsOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        if isinstance(obj, User):
            
            return request.user == obj
        
        return request.user == obj.owner
    
    