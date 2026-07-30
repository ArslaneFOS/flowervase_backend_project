from ninja import NinjaAPI
from flowers_and_vase.api import router as flowervase_router
from flowervase_backend_project.auth import AppTokenAuth

api = NinjaAPI(auth=AppTokenAuth(), title="Flowers and Vase API", version="1.0.0")

api.add_router("/flowervase/", flowervase_router)