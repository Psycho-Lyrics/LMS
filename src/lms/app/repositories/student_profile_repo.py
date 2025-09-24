from fastapi_pagination import set_page, set_params
from fastapi_pagination.cursor import CursorPage, CursorParams
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlalchemy import select
from fastapi_pagination.default import Page, Params
from src.lms.app.schemas.student_profile_schema import StudentProfileSchema
from src.lms.app.repositories.base_repo import BaseRepo
from src.lms.app.models import StudentProfile

class StudentProfileRepo(BaseRepo):
    def __init__(self, session):
        super().__init__(StudentProfile, session)

    async def get_all_paginated(self, page: int, size: int):
        set_page(Page[StudentProfileSchema])
        set_params(Params(page=page, size=size))

        params = Params(page=page, size=size)

        query = super().get_all_query()

        paginated_page = await paginate(conn=self.session, query=query, params=params)

        return paginated_page

