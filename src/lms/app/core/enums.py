from enum import Enum

class ModuleSectionType(Enum):
    PRACTICE = 'practice'
    LECTURE = 'lecture'

class EducationalLevel(Enum):
    BACHELOR = "Бакалавр"
    MASTERS = "Магистратура"

class QuestionType(Enum):
    SINGLE = "single"
    MULTIPLE = "multiple"
    MATCHING = "matching"
    ORDER = "order"
    OPEN = "open"

class QuestionMediaType(Enum):
    VIDEO = "video"
    PHOTO = "photo"
    FORMULA = "formula"

class CourseStatus(Enum):
    IN_PROGRESS = "В разработке"
    PUBLISHED = "Опубликован"


# class ModelSectionContentType(Enum):
#     TEXT = "text"
#     CODE = "code"
#     IMAGE = "image"
#     VIDEO = "video"
#     FILES = "files"
#     TABLE = "table"
#     AUDIO = "audio"
#     HINT = "hint"
