from enum import Enum

class ModuleSectionType(Enum):
    PRACTICE = 'practice'
    LECTURE = 'lecture'
    TEST = 'test'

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
    AUDIO = "audio"
    PHOTO = "photo"
    FORMULA = "formula"

class CourseStatus(Enum):
    IN_PROGRESS = "В разработке"
    PUBLISHED = "Опубликован"

class BlockType(Enum):
    TEXT = "text"
    FORMULA = "formula"
    VIDEO_LINK = "video_link"

    VIDEO = "video"
    IMAGE = "image"
    FILE = "files"
    CODE = "code"
    AUDIO = "audio"

    CALLOUT = "callout"
    BUTTON = "button"
    TABLE = "table"
