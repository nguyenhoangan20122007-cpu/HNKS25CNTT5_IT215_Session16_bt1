# Phần 1: Báo cáo lỗi
# Quan hệ	Dòng sai	Nguyên nhân	Cách sửa
# 1-1 Student - Profile	profile = relationship("Profile", back_populates="student") và student_id = Column(Integer, ForeignKey("students.id"))	Thiếu uselist=False và unique=True, nên 1 sinh viên có thể có nhiều profile	Thêm uselist=False và unique=True
# 1-N Department - Student	students = relationship("Student", back_populates="department_id")	back_populates phải trỏ đến relationship, không trỏ đến cột khóa ngoại	Sửa thành back_populates="department"
# N-N Student - Course	courses = relationship("Course", back_populates="students")	Thiếu secondary=student_course, SQLAlchemy không biết bảng trung gian	Thêm secondary=student_course
# Code đã sửa
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

student_course = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)

    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")

    profile = relationship("Profile", back_populates="student", uselist=False)

    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))

    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    student = relationship("Student", back_populates="profile")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )