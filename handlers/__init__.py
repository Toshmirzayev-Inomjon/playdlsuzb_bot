from .start import router as start_router
from .menu import router as menu_router
from .admin import router as admin_router
from .donate import router as donate_router

routers = [start_router, menu_router, admin_router, donate_router]
