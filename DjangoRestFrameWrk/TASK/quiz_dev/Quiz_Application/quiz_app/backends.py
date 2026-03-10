from django.contrib.auth.backends import BaseBackend

from quiz_app.models import User

class EmailBackend(BaseBackend):

    def authenticate(self, request, username = ..., password = ..., **kwargs):
        
        try:

            valid_user = User.objects.get(email = username)

            if valid_user.check_password(password):

                return valid_user
            
            else:

                return None

        except:

            return None
        
    def get_user(self, user_id):
        return User.objects.get(id = user_id)