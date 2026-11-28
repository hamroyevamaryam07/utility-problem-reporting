import asyncio
from getpass import getpass
from sqlalchemy import select
from app.database import AsyncSessionLocal, init_db
from app.models import User, Role
from app.security import hash_password


async def main():
    await init_db()
    username = input("Admin username: ").strip()
    full_name = input("Admin full name: ").strip() or "System Administrator"
    password = getpass("Admin password (kamida 8 belgi): ")
    if len(password) < 8:
        print("Parol kamida 8 belgidan iborat bo‘lsin.")
        return
    async with AsyncSessionLocal() as db:
        exists = await db.scalar(select(User).where(User.username == username))
        if exists:
            print("Bu username mavjud.")
            return
        admin = User(full_name=full_name, username=username,
                     password_hash=hash_password(password), role=Role.admin)
        db.add(admin)
        await db.commit()
        print("Admin muvaffaqiyatli yaratildi.")


if __name__ == "__main__":
    asyncio.run(main())
