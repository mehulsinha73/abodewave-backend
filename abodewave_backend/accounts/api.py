from ninja_extra import NinjaExtraAPI, api_controller, http_get
from ninja_jwt.authentication import JWTAuth

from accounts.schemas import UserSchema

@api_controller("/accounts", tags=["Accounts"])
class AccountsAPI:
    @http_get("/user", response=UserSchema, auth=JWTAuth())
    def getUser(self, request):
        print(request)
        return request.user