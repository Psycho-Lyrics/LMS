from lms.app.repositories.test_repo import TestRepo
from lms.app.schemas.question_schema import CreateQuestionSchema
from src.lms.app.repositories.question_repo import QuestionRepo
from src.lms.app.core.utils import get_static_path, is_valid_uuid
import aiofiles
from fastapi import File, HTTPException


class QuestionService:
    def __init__(self, question_repo: QuestionRepo, test_repo: TestRepo):
        self.question_repo = question_repo
        self.test_repo = test_repo

    async def add_question_to_test(self,question_data: CreateQuestionSchema, image: File):
        test = await self.test_repo.get_by_id(question_data.test_id)

        if not test:
            raise HTTPException(404, "Тест не найден по указанному uuid")

        if question_data.media.type.value == "formula":
            question_data.formula = question_data.media.info
        else:
            current_media_path: str = ""
            if question_data.media.type.value == "video" and image:
                current_media_path = get_static_path() / "courses" / "videos" / image.filename
            elif question_data.media.type.value == "photo" and image:
                current_media_path = get_static_path() / "courses" / "images" / image.filename

            async with aiofiles.open(current_media_path, "wb") as f:
                content = await image.read()
                await f.write(content)
            question_data.media_url = str(current_media_path)

        await self.question_repo.add_question_to_test(test, question_data)

        return {"message": "Вопрос успешно добавлен"}