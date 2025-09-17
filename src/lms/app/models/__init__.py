from src.lms.app.models.base import Base

# --- COURSES PACKAGE ---

from src.lms.app.models.courses.course import Course
from src.lms.app.models.courses.module import Module
from src.lms.app.models.courses.module_section import ModuleSection
from src.lms.app.models.courses.module_section_block import ModuleSectionBlock

# --- ACADEMIC PACKAGE ---

from src.lms.app.models.academic.student_group import StudentGroup
from src.lms.app.models.academic.grades import Grade

# --- ASSESSMENTS PACKAGE

from src.lms.app.models.assesments.assignment import Assignment
from src.lms.app.models.assesments.assignment_type import AssignmentType
from src.lms.app.models.assesments.group_assignment import GroupAssignments
from src.lms.app.models.assesments.option import Option
from src.lms.app.models.assesments.question import Question
from src.lms.app.models.assesments.test import Test

# --- USERS PACKAGE ---

from src.lms.app.models.users.student_profile import StudentProfile
from src.lms.app.models.users.teacher_profile import TeacherProfile