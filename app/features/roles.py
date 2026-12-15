"""Server-enforced member and administrator boundaries for APP-003."""

from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from app import security

router = APIRouter()


@router.get("/api/admin")
def admin_api(request: Request):
    """Return admin-only data after checking the user's current database role."""
    user = security.require_admin(request)
    return {"message": "Admin access granted.", "username": user["username"]}


@router.get("/admin", include_in_schema=False)
def admin_page(request: Request):
    """Redirect anonymous visitors; deny members even when they type the URL."""
    if security.authenticate(request) is None:
        return RedirectResponse("/login", status_code=303)
    user = security.require_user(request)
    if user["role"] != "admin":
        return request.app.state.templates.TemplateResponse(
            request=request, name="admin_denied.html", context={}, status_code=403
        )
    return request.app.state.templates.TemplateResponse(
        request=request, name="admin.html", context={"username": user["username"]}
    )
