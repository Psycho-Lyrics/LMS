from fastapi import Depends

from sqlalchemy.orm import Session

from typing import Annotated

from dependencies import get_db

AsyncLocalSession = Annotated[Session, Depends(get_db)]

