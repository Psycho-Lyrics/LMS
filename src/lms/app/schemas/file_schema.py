from pydantic import BaseModel

class FileResponseSchema(BaseModel):
    file_path: str