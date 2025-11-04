from ninja_extra import NinjaExtraAPI, api_controller, http_get
from ninja_jwt.authentication import JWTAuth

from accounts.schemas import UserSchema

@api_controller("/dashboard", tags=["Dashboard"])
class DashboardAPI:
    @http_get("/hello")
    def hello(self, request):
        return {"result": "request"}
