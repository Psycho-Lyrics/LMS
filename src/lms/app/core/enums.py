from enum import Enum

class ModuleSectionType(Enum):
    PRACTICE = 'practice'
    LECTURE = 'lecture'

class EducationalLevel(Enum):
    BACHELOR="Бакалавр"
    MASTERS="Магистратура"

class QuestionType(Enum):
    SINGLE="single",
    MULTIPLE="multiple"
    MATCHING="matching"