from pydantic import BaseModel

class FileResponseSchema(BaseModel):
    file_path: str

class DownloadFileSchema(BaseModel):
    file_path: str
    file_name: str