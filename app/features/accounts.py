"""APP-002 account routes using the prepared SQLite and security helpers."""

from typing import Annotated

from fastapi import APIRouter, Form, Header, HTTPException, Request, Response, status
from fastapi.responses import RedirectResponse
from pydantic import ValidationError

from app import security
from app.schemas import LoginInput, PublicUser, SignupInput

router = APIRouter()


def _safe_username(value: str) -> str:
    """Keep only a validated username after a failed form request."""
    try:
        return SignupInput(
            username=value, password="a disposable safe password"
        ).username
    except ValidationError:
        return ""


def _form_response(
    request: Request,
    template_name: str,
    *,
    username: str = "",
    error: str | None = None,
    status_code: int = 200,
):
    """Render a form with a same-origin CSRF token without echoing a password."""
    cookie_response = Response()
    token = security.csrf_token(request, cookie_response)
    response = request.app.state.templates.TemplateResponse(
        request=request,
        name=template_name,
        context={"csrf_token": token, "username": username, "error": error},
        status_code=status_code,
    )
    for header, value in cookie_response.headers.items():
        if header.lower() == "set-cookie":
            response.headers.append(header, value)
    return response


@router.get("/api/csrf")
def csrf(request: Request, response: Response):
    """Create or reuse the synchronizer token needed by browser requests."""
    return {"csrf_token": security.csrf_token(request, response)}


@router.post(
    "/api/signup", response_model=PublicUser, status_code=status.HTTP_201_CREATED
)
def api_signup(
    payload: SignupInput,
    request: Request,
    csrf_token: Annotated[str | None, Header(alias="X-CSRF-Token")] = None,
):
    """Create a member through the JSON API after validating CSRF state."""
    security.require_csrf(request, csrf_token)
    security.limit_signup(request)
    return security.signup(
        request.app.state.settings, payload.username, payload.password
    )


@router.post("/api/login", response_model=PublicUser)
def api_login(
    payload: LoginInput,
    request: Request,
    response: Response,
    csrf_token: Annotated[str | None, Header(alias="X-CSRF-Token")] = None,
):
    """Start a protected session without returning its token in JSON."""
    security.require_csrf(request, csrf_token)
    return security.login(request, response, payload.username, payload.password)


@router.get("/api/me", response_model=PublicUser)
def api_me(request: Request):
    """Return safe identity details only for a live signed-in session."""
    return security.require_user(request)


@router.post("/api/logout")
def api_logout(
    request: Request,
    response: Response,
    csrf_token: Annotated[str | None, Header(alias="X-CSRF-Token")] = None,
):
    """Revoke the server-side session for an API client."""
    security.require_csrf(request, csrf_token)
    security.logout(request, response)
    return {"ok": True}


@router.get("/signup", include_in_schema=False)
def signup_form(request: Request):
    """Show the browser signup form."""
    return _form_response(request, "signup.html")


@router.post("/signup", include_in_schema=False)
def signup_form_submit(
    request: Request,
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
    csrf_token: Annotated[str, Form()],
):
    """Create an account from the browser form and keep safe input on errors."""
    try:
        security.require_csrf(request, csrf_token)
        credentials = SignupInput(username=username, password=password)
        security.limit_signup(request)
        security.signup(
            request.app.state.settings, credentials.username, credentials.password
        )
    except (HTTPException, ValidationError) as error:
        detail = (
            error.detail
            if isinstance(error, HTTPException)
            else "Check your username and password."
        )
        return _form_response(
            request,
            "signup.html",
            username=_safe_username(username),
            error=str(detail),
            status_code=error.status_code if isinstance(error, HTTPException) else 422,
        )
    return RedirectResponse("/login", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/login", include_in_schema=False)
def login_form(request: Request):
    """Show the browser login form."""
    return _form_response(request, "login.html")


@router.post("/login", include_in_schema=False)
def login_form_submit(
    request: Request,
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
    csrf_token: Annotated[str, Form()],
):
    """Authenticate a browser form request and redirect into the member space."""
    try:
        security.require_csrf(request, csrf_token)
        credentials = LoginInput(username=username, password=password)
        response = RedirectResponse("/dashboard", status_code=status.HTTP_303_SEE_OTHER)
        security.login(request, response, credentials.username, credentials.password)
        return response
    except (HTTPException, ValidationError) as error:
        detail = (
            error.detail
            if isinstance(error, HTTPException)
            else "Check your username and password."
        )
        return _form_response(
            request,
            "login.html",
            username=_safe_username(username),
            error=str(detail),
            status_code=error.status_code if isinstance(error, HTTPException) else 422,
        )


@router.get("/dashboard", include_in_schema=False)
def dashboard(request: Request):
    """Show a simple welcome only to a signed-in member."""
    user = security.authenticate(request)
    if user is None:
        return RedirectResponse("/login", status_code=status.HTTP_303_SEE_OTHER)
    return _form_response(request, "dashboard.html", username=user["username"])


@router.post("/logout", include_in_schema=False)
def logout_form(request: Request, csrf_token: Annotated[str, Form()]):
    """Revoke the browser session and return to the public homepage."""
    security.require_csrf(request, csrf_token)
    response = RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
    security.logout(request, response)
    return response
