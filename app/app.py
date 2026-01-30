from fastapi import FastAPI , HTTPException , File , UploadFile , Depends
from app.Schema import CreatePost
from app.db import create_db_and_tables , Post , get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    caption: str = Form(" "),
    session: AsyncSession = Depends(get_async_session)
):
    post = Post(
        caption = caption,
        image_url = "dummyurl",
        file_type = "image",
        file_name = "dummmy"
    )

    session.add(post)
    await session.commit()
    await session.refresh(post)
    return post

@app.get("/feed")
async def get_feed(
    session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(select(Post).order_by(Post.createdAt.desc()))
    posts = [row[0] for row in result.all()]
    posts_data = []
    for post in posts:
        posts_data.append(
            {
                "id": post.id,
                "caption": post.caption,
                "image_url": post.url,
                "file_type": post.fileType,
                "file_name": post.fileName,
                "created_at": post.createdAt.isoformat()
            }
        )

    return {"post":posts_data}
