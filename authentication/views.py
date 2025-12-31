
import base64
from django.http import HttpRequest

from statelessauth.contrib.auth.models import User

def user_acquire_view (request: HttpRequest) -> "User | None":
    import django.contrib.auth.models as dmodels

    if request.method != "POST":
        return None

    credentials = request.headers.get("Credentials")
    if credentials is None:
        return None

    credentials = credentials.split(".")
    if len(credentials) != 2:
        return None

    username, password = credentials
    username = base64.b64decode(username).decode()
    password = base64.b64decode(password).decode()

    users = list( dmodels.User.objects.filter( username = username ) )
    if len(users) == 0: return None
    user = users[0]

    if not user.check_password(password):
        return None

    return User.from_user(user)

