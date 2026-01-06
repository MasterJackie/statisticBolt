from sqlalchemy import BigInteger, Boolean, Column, DateTime, Float, ForeignKey, Index, Integer, String, Text, JSON, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from typing import Optional
import datetime

class Base(DeclarativeBase):
    pass

class Project(Base):
    """项目基本信息表"""
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, autoincrement=True)
    project_name = Column(String(255), nullable=False, comment="项目名称")
    project_code = Column(String(100), unique=True, nullable=False, comment="项目代码")
    status = Column(String(50), nullable=False, default="active", comment="项目状态")
    description = Column(Text, nullable=True, comment="项目描述")
    start_date = Column(DateTime, nullable=True, comment="开始日期")
    end_date = Column(DateTime, nullable=True, comment="结束日期")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), nullable=True)

    # 关系
    stats = relationship("ProjectStats", back_populates="project")

    __table_args__ = (
        Index("ix_projects_code", "project_code"),
        Index("ix_projects_status", "status"),
    )

class ProjectStats(Base):
    """项目统计表（每日/月度统计）"""
    __tablename__ = "project_stats"

    id = Column(Integer, primary_key=True, autoincrement=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, comment="项目ID")
    stat_date = Column(DateTime, nullable=False, comment="统计日期")
    stat_type = Column(String(50), nullable=False, comment="统计类型: daily/monthly")
    total_tasks = Column(Integer, nullable=False, default=0, comment="总任务数")
    completed_tasks = Column(Integer, nullable=False, default=0, comment="完成任务数")
    in_progress_tasks = Column(Integer, nullable=False, default=0, comment="进行中任务数")
    pending_tasks = Column(Integer, nullable=False, default=0, comment="待处理任务数")
    completion_rate = Column(Float, nullable=False, default=0.0, comment="完成率（0-100）")
    total_hours = Column(Float, nullable=False, default=0.0, comment="总工时")
    billable_hours = Column(Float, nullable=False, default=0.0, comment="计费工时")
    budget_used = Column(Float, nullable=False, default=0.0, comment="已使用预算")
    budget_total = Column(Float, nullable=False, default=0.0, comment="总预算")
    team_members = Column(Integer, nullable=False, default=0, comment="团队成员数")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # 关系
    project = relationship("Project", back_populates="stats")

    __table_args__ = (
        Index("ix_stats_project_date", "project_id", "stat_date"),
        Index("ix_stats_date", "stat_date"),
    )

class Task(Base):
    """任务表"""
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, comment="项目ID")
    task_name = Column(String(255), nullable=False, comment="任务名称")
    status = Column(String(50), nullable=False, default="pending", comment="任务状态")
    priority = Column(String(50), nullable=False, default="medium", comment="优先级")
    assignee = Column(String(100), nullable=True, comment="负责人")
    estimated_hours = Column(Float, nullable=False, default=0.0, comment="预估工时")
    actual_hours = Column(Float, nullable=False, default=0.0, comment="实际工时")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), nullable=True)
    completed_at = Column(DateTime, nullable=True, comment="完成时间")

    __table_args__ = (
        Index("ix_tasks_project", "project_id"),
        Index("ix_tasks_status", "status"),
    )

