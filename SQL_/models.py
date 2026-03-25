import datetime
from typing import Optional, Annotated
from database import Base, str_256
from sqlalchemy.orm import Mapped, mapped_column, relationship, column_property
from typing import Optional
import enum



from sqlalchemy import (
    TIMESTAMP,
    CheckConstraint,
    Column,
    Enum,
    ForeignKey,
    Integer,
    Index,
    MetaData,
    PrimaryKeyConstraint,
    String,
    Table,
    text,
    REAL,
    func,
    select
)


intpk = Annotated[int, mapped_column(primary_key=True)]
created_at = Annotated[datetime.datetime, mapped_column(server_default=text("TIMEZONE('utc', now())"))]
updated_at = Annotated[datetime.datetime, mapped_column(
        server_default=text("TIMEZONE('utc', now())"),
        onupdate=datetime.datetime.utcnow,
    )]


class WorkersOrm(Base):
    __tablename__ = "workers"

    id: Mapped[intpk]
    firstname: Mapped[str]

    resumes: Mapped[list["ResumesOrm"]] = relationship(
        back_populates="worker",
        viewonly=True
    )

    resumes_parttime: Mapped[list["ResumesOrm"]] = relationship(
        back_populates="worker",
        primaryjoin="and_(WorkersOrm.id == ResumesOrm.worker_id, ResumesOrm.workload == 'parttime')",
        order_by="ResumesOrm.id.desc()",
        viewonly=True
    )

class Workload(enum.Enum):
    parttime = "parttime"
    fulltime = "fulltime"


class ResumesOrm(Base):
    __tablename__ = "resumes"

    id: Mapped[intpk]
    title: Mapped[str_256]
    compensation: Mapped[Optional[int]]
    workload: Mapped[Workload]
    worker_id: Mapped[int] = mapped_column(ForeignKey("workers.id", ondelete="CASCADE"))
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]
    experience: Mapped[Optional[float]]

    worker: Mapped["WorkersOrm"] = relationship(
        back_populates='resumes',
        viewonly=True
    )

    repr_cols_num = 8
    repr_cols = ()

    __table_args__ = (
        PrimaryKeyConstraint("id"),
        Index("title_index", "title"),
        CheckConstraint("compensation > 0", name="check_compensation_positive")
    )



class SpendingOrm(Base):
    __tablename__ = 'spending'

    id: Mapped[intpk]
    price: Mapped[Optional[int]]
    created_at: Mapped[created_at]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    users: Mapped["UsersOrm"] = relationship(
        back_populates='spending'
    )

class UsersOrm(Base):
    __tablename__ = 'users'

    id: Mapped[intpk]
    first_name: Mapped[str_256]
    last_name: Mapped[str_256]
    email: Mapped[str_256]
    age: Mapped[float]
    loc: Mapped[str_256]
    new_id: Mapped[int]
    salary: Mapped[Optional[int]]

    spending: Mapped[list["SpendingOrm"]] = relationship(
        back_populates='users'
    )

metadata_obj = MetaData()

workers_table = Table(
    'workers',
    metadata_obj,
    Column('id', Integer, primary_key=True),
          Column('firstname', String)
)



resumes_table = Table(
    "resumes",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("title", String(256)),
    Column("compensation", Integer, nullable=True),
    Column("workload", Enum(Workload)),
    Column("workers_id", ForeignKey("workers.id", ondelete="CASCADE")),
    Column("created_at", TIMESTAMP,server_default=text("TIMEZONE('utc', now())")),
    Column("updated_at", TIMESTAMP,server_default=text("TIMEZONE('utc', now())"), onupdate=datetime.datetime.utcnow),
    Column('experience', REAL)
)














