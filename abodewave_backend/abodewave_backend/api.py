from ninja_extra import NinjaExtraAPI
from ninja_jwt.controller import NinjaJWTDefaultController

from accounts.api import AccountsAPI
from dashboard.api import DashboardAPI

api = NinjaExtraAPI()
api.register_controllers(NinjaJWTDefaultController)

api.register_controllers(AccountsAPI)
api.register_controllers(DashboardAPI)