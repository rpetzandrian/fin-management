"""Authentication endpoints — login and register."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.auth_dto import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.application.services.auth_service import AuthService
from app.adapters.api.dependencies import get_current_user, get_db
from app.infrastructure.models.user_model import UserModel
from app.infrastructure.repositories.user_repository_impl import UserRepositoryImpl

auth_router = APIRouter()
auth_service = AuthService()


@auth_router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    """
    Authenticate user and return JWT token.

    - FR-08: Authentication with valid credentials.
    - Session timeout handled via JWT expiration.
    """
    user_repo = UserRepositoryImpl(db)
    user = await user_repo.get_by_username(request.username)

    if not user or not auth_service.verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username atau password salah",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Akun tidak aktif",
        )

    access_token = auth_service.create_access_token(data={"sub": str(user.id)})
    return TokenResponse(access_token=access_token)


@auth_router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """
    Register a new admin user.

    Validates that username and email are unique.
    Password is hashed with bcrypt before storage.
    """
    user_repo = UserRepositoryImpl(db)

    # Check uniqueness
    if await user_repo.get_by_username(request.username):
        raise HTTPException(status_code=400, detail="Username sudah terdaftar")

    if await user_repo.get_by_email(request.email):
        raise HTTPException(status_code=400, detail="Email sudah terdaftar")

    # Create user
    new_user = UserModel(
        username=request.username,
        email=request.email,
        full_name=request.full_name,
        hashed_password=auth_service.hash_password(request.password),
    )

    created_user = await user_repo.create(new_user)

    return UserResponse(
        id=str(created_user.id),
        username=created_user.username,
        email=created_user.email,
        full_name=created_user.full_name,
        is_active=created_user.is_active,
    )


@auth_router.get("/me", response_model=UserResponse)
async def get_me(current_user: UserModel = Depends(get_current_user)):
    """Get the currently authenticated user's profile."""
    return UserResponse(
        id=str(current_user.id),
        username=current_user.username,
        email=current_user.email,
        full_name=current_user.full_name,
        is_active=current_user.is_active,
    )
