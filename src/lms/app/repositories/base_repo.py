import logging

from typing import List

from sqlalchemy.exc import SQLAlchemyError

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload


logger = logging.getLogger("lms")


class BaseRepo:
    def __init__(self, model, session: AsyncSession):
        self.model = model
        self.session = session

    async def add_all(self, data_all):
        response = []
        for data in data_all:
            new_instance = self.model(**data)
            response.append(new_instance)
            self.session.add(new_instance)
            try:
                await self.session.commit()
            except SQLAlchemyError as e:
                await self.session.rollback()
                raise e
        return response

    async def add_instance(self, data):
        new_instance = self.model(**data)
        self.session.add(new_instance)
        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return new_instance

    async def get_all(self, relationships: List[str] = None):
        query = select(self.model)

        if relationships:
            for rel in relationships:
                query = query.options(selectinload(getattr(self.model, rel)))

        result = await self.session.execute(query)
        records = result.scalars().unique().all()
        return records

    # Метод для образования запроса на отображения списка объектов, без результата
    # Только сам запрос. Сделанно для пагинации
    def get_all_query(self, relationships: List[str] = None):
        query = select(self.model)
        if relationships:
            for rel in relationships:
                query = query.options(selectinload(getattr(self.model, rel)))
        return query
    async def get_by_id(self, uuid, relationships: List[str] = None):
        query = select(self.model).filter_by(id=uuid)

        if relationships:
            for rel in relationships:
                parts = rel.split('.')
                current_model_class = self.model

                load_option = selectinload(getattr(current_model_class, parts[0]))

                if len(parts) > 1:
                    current_model_class = getattr(current_model_class, parts[0]).property.mapper.class_
                    for part in parts[1:]:
                        load_option = load_option.selectinload(getattr(current_model_class, part))
                        current_model_class = getattr(current_model_class, part).property.mapper.class_
                query = query.options(load_option)

        result = await self.session.execute(query)
        record = result.scalar_one_or_none()

        return record

    async def update(self, instance, data):
        for key, value in data.items():
            setattr(instance, key, value)

        try:
            await self.session.commit()
        except SQLAlchemyError as e:
            await self.session.rollback()
            raise e

        return instance

    async def delete_by_id(self, uuid):
        instance = await self.session.get(self.model, uuid)

        if not instance:
            raise ValueError(f"{self.model.__name__} with id {uuid} not found")

        await self.session.delete(instance)
        await self.session.commit()
        return True