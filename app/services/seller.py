import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.config import security_settings
from app.api.schemas.seller import SellerCreate
from app.database.models import Seller
from passlib.context import CryptContext

password_context = CryptContext(schemes=["argon2"], deprecated="auto")


class SellerService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, credentials: SellerCreate) -> Seller:
        seller = Seller(
            **credentials.model_dump(exclude=["password"]),
            password_hash=password_context.hash(credentials.password)
        )

        self.session.add(seller)
        await self.session.commit()
        await self.session.refresh(seller)

        return seller

    async def token(self, email: str, password: str) -> str:
        result = await self.session.execute(
            select(Seller).where(Seller.email == email)
        )
        seller = result.scalar_one_or_none()

        if seller is None or not password_context.verify(password, seller.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email or password is wrong"
            )

        token = jwt.encode(
            payload={
                "user": {
                    "name": seller.name,
                    "email": seller.email
                },
                "exp": datetime.utcnow() + timedelta(days=1)
            },
            key=security_settings.JWT_SECRET,
            algorithm=security_settings.JWT_ALGORITHM
        )

        return token