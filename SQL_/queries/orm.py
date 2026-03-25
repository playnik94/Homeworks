
from sqlalchemy import insert, select, Integer, and_, func, delete, Float
from sqlalchemy.orm import aliased, selectinload, joinedload, contains_eager
from sympy import partition

from SQL_.database import sync_engine, async_engine, sync_session_factory, async_session_factory, Base
from SQL_.models import WorkerOrm, metadata_obj, ResumesOrm, Workload, SpendingOrm, UsersOrm
from SQL_.models import resumes_table

class SyncORM:
    @staticmethod
    def create_tables():
        sync_engine.echo = False
        Base.metadata.drop_all(sync_engine)
        Base.metadata.create_all(sync_engine)
        sync_engine.echo = True

    @staticmethod
    def drops_table_data():
        with sync_session_factory() as session:
            session.execute(delete(WorkerOrm))
            session.commit()

    @staticmethod
    def insert_workers():
        with sync_session_factory() as session:
            worker_bobr = WorkerOrm(firstname="Nikita")
            worker_volk = WorkerOrm(firstname="Pasha")
            session.add_all([worker_bobr, worker_volk])
            session.flush()
            session.commit()

    @staticmethod
    def select_resumes():
        with sync_session_factory() as session:
            # worker_id = 1
            # worker_jack = session.get(WorkerOrm, worker_id)
            stmt = select(ResumesOrm)

            workers = session.execute(stmt)
            res = workers.scalars().all()
            for i in res:
                print(i)

    @staticmethod
    def update_resumes_column_experience(res_id, new_exp):
        with sync_session_factory() as session:
            resumes = session.get(ResumesOrm, res_id)
            if resumes:
                resumes.experience = new_exp
                session.commit()
                print(f'ID: {res_id} update to {new_exp}')
            else:
                print(f'not found: {res_id}')

    @staticmethod
    def update_worker(id_: int, new_firstname: str):
        with sync_session_factory() as session:
            worker = session.get(WorkerOrm, id_)
            worker.firstname = new_firstname
            session.commit()

    @staticmethod
    def insert_resumes():
        with sync_session_factory() as session:
            resume_jack_1 = ResumesOrm(
                title = "Python Junior Developer", compensation=50_000, worload=Workload.fulltime, worker_id=1)
            resume_jack_2 = ResumesOrm(
                title = "Python Developer", compensation=150_000, workload=Workload.fulltime, worker_id=1)
            resume_michael_1 = ResumesOrm(
                title = "Python Data Engineer", compensation=250_000, workload=Workload.fulltime, worker_id=2)
            resume_michael_2 = ResumesOrm(
                title = "Data Scientist", compensation=300_000, worload=Workload.fulltime, worker_id=2)
            session.add_all([resume_jack_1, resume_jack_2,
                             resume_michael_1, resume_michael_2])
            session.commit()
            sync_engine.echo=True


    @staticmethod
    def insert_additional_resume():
        with sync_session_factory() as session:
            workers = [
                {"firstname": "Artem"},
                {"firstname": "Roman"},
                {"firstname": "Pert"},
            ]
            resumes = [
                {"title": "Python developer", "compensation": 60_000, "workload": "fulltime", "worker_id": 3},
                {"title": "Machine Learning Engineer", "compensation": 70_000, "workload": "parttime", "worker_id": 3},
                {"title": "Python Data Scientist", "compensation": 80_000, "workload": "parttime", "worker_id": 4},
                {"title": "Python Analyst", "compensation": 90_000, "workload": "fulltime", "worker_id": 4},
                {"title": "Python Junior Developer", "compensation": 100_000, "workload": "fulltime", "worker_id": 5}
            ]
            insert_workers = insert(WorkerOrm).values(workers)
            insert_resumes = insert(ResumesOrm).values(resumes)
            session.execute(insert_workers)
            session.execute(insert_resumes)
            session.commit()

    @staticmethod
    def join_cte_subquery_window_func():
        """
        WITH helper2 AS (
            SELECT *, compensation-avg_workload_compensation AS compensation_diff
            FROM
            (SELECT
                w.id,
                w.firstname,
                r.compensation,
                r.workload,
                avg(r.compensation) OVER (PARTITION BY workload)::int AS avg_workload_compensation
            FROM resumes r
            JOIN workers w ON r.worker_id = w.id) helper1
        )
        SELECT * FROM helper2
        ORDER BY compensation_diff DESC;
        """
        with sync_session_factory() as session:
            r = aliased(ResumesOrm)
            w = aliased(WorkerOrm)
            subq = (
                select(
                    r,
                    w,
                    func.avg(r.compensation).over(partition_by=r.workload).cast(Integer).label(
                        "avg_workload_compensation"),
                )
                # .select_from(r)
                .join(r, r.worker_id == w.id).subquery("helper1")
            )
            cte = (
                select(
                    subq.c.worker_id,
                    subq.c.firstname,
                    subq.c.compensation,
                    subq.c.workload,
                    subq.c.avg_workload_compensation,
                    (subq.c.compensation - subq.c.avg_workload_compensation).label("compensation_diff"),
                )
                .cte("helper2")
            )
            query = (
                select(cte)
                .order_by(cte.c.compensation_diff.desc())
            )

            res = session.execute(query)
            result = res.all()
            for i in result:
                print(i)

    @staticmethod
    def select_workers_with_lazy_relationship():
        with sync_session_factory() as session:
            query = (
                select(WorkerOrm)
            )
            res = session.execute(query)
            result = res.scalars().all()

            resumes_1 = result[0].resumes
            print(resumes_1)
            #
            # resumes_2 = result[1].resumes
            # print(resumes_2)

    @staticmethod
    def select_workers_with_join_relationship():
        with sync_session_factory() as session:
            query = (
                select(WorkerOrm)
                .options(joinedload(WorkerOrm.resumes))
            )
            res = session.execute(query)
            result = res.unique().scalars().all()

            worker_1_resumes = result[0].resumes
            print(worker_1_resumes)

            worker_2_resumes = result[1].resumes
            print(worker_2_resumes)

    @staticmethod
    def select_workers_with_select_in_relationship():
        with sync_session_factory() as session:
            query = (
                select(WorkerOrm)
                .options(selectinload(WorkerOrm.resumes))

            )
            res = session.execute(query)
            result = res.unique().scalars().all()

            worker_1_resumes = result[0].resumes
            print(worker_1_resumes)

            worker_2_resumes = result[1].resumes
            print(worker_2_resumes)

    @staticmethod
    def select_workers_with_condition_relationship():
        with sync_session_factory() as session:
            query = (
                select(WorkerOrm)
                .options(selectinload(WorkerOrm.resumes_parttime))
            )
            res = session.execute(query)
            result = res.scalars().all()

            for i in result:
                print(i)

    @staticmethod
    def get_low_compensation():
        with sync_session_factory() as session:
            r = aliased(ResumesOrm)
            w = aliased(WorkerOrm)
            avg_comp = (select(func.avg(ResumesOrm.compensation).cast(Float))
                        .where(ResumesOrm.workload == 'fulltime')
                        .scalar_subquery()
                        )
            main_query = (
                select(
                    w.firstname,
                    r.title,
                    r.compensation,
                    r.workload

                )
                .where(r.compensation < avg_comp, r.workload == 'fulltime')
                .join(r, r.worker_id == w.id)

            )
            res = session.execute(main_query)
            result = res.unique().all()
            for i in result:
                print(i)


    @staticmethod
    def diff_avg_compensation():
        with sync_session_factory() as session:
            r = aliased(ResumesOrm)
            w = aliased(WorkerOrm)
            subq = (
                select(
                    r,
                    w,
                    func.avg(r.compensation).over(partition_by=r.workload).cast(
                        Integer).label('avg_comp')
                )
                .join(r, r.worker_id == w.id).subquery('helper1')
            )
            cte = (
                select(
                    subq.c.firstname,
                    subq.c.title,
                    subq.c.compensation,
                    (subq.c.compensation - subq.c.avg_comp).label('diff'),
                    subq.c.workload,

                )
                .cte('helper2')
            )
            query = (
                select(cte)
                .order_by(cte.c.diff.desc())
            )
            res = session.execute(query)
            result = res.all()
            for i in result:
                print(i)

    @staticmethod
    def part_time_workers():
        with sync_session_factory() as session:
            subq = (
                select(ResumesOrm.id.label("parttime_resume_id"))
                .filter(ResumesOrm.worker_id == WorkerOrm.id)
                .order_by(WorkerOrm.id.desc())
                .limit(2)
                .scalar_subquery()
                .correlate(WorkerOrm)

            )
            query = (
                select(WorkerOrm)
                .join(ResumesOrm, ResumesOrm.id.in_(subq))
                .options(contains_eager(WorkerOrm.resumes))
            )
            res = session.execute(query)
            result = res.scalars().all()
            print(result)

    # @staticmethod
    # def select_join():
    #     with sync_session_factory() as session:
    #         query = (select(WorkerOrm).join(WorkerOrm.resumes))
    #         res = session.execute(query)
    #         result = res.unique().scalars().all()
    #         for i in result:
    #             print(i)

    @staticmethod
    def worker_with_eager_resumes():
        with sync_session_factory() as session:
            query = (select(WorkerOrm, ResumesOrm).join(WorkerOrm.resumes_fulltime))
            res = session.execute(query)
            result = res.scalars().all()
            for i in result:
                print(i)

    @staticmethod
    def select_spending():
        with sync_session_factory() as session:
            query = select(SpendingOrm)
            result = session.execute(query)
            res = result.scalars().all()
            for i in res:
                print(i)

    @staticmethod
    def select_users_joinload():
        with sync_session_factory() as session:
            query = (select(SpendingOrm).options(selectinload(SpendingOrm.users)).order_by(SpendingOrm.id))
            result = session.execute(query)
            res = result.unique().scalars().all()
            for i in res:
                print(i)

    @staticmethod
    def select_users_join():
        with sync_session_factory() as session:
            query = (select(UsersOrm, SpendingOrm).join(UsersOrm.spending).order_by(UsersOrm.id))
            result = session.execute(query)
            res = result.scalars().all()
            for i in res:
                print(i)


    @staticmethod
    def users_join_spending_sum_totalspending():
        with sync_session_factory() as session:
            amount = func.sum(SpendingOrm.price).label('total_spending')
            total = func.count(SpendingOrm.id).label('total_amount_of_expenses')
            query = (select(UsersOrm.first_name,
                            amount,
                            total)
                     .join(UsersOrm.spending)
                     .group_by(UsersOrm.first_name)
                     )
            result = session.execute(query)
            res = result.all()
            for i in res:
                print(i)


class AsyncORM:

    @staticmethod
    async def create_table():
        async with async_engine.begin() as conn:
            await conn.run_sync(metadata_obj.drop_all)
            await conn.run_sync(metadata_obj.create_all)

    @staticmethod
    async def insert_workers(new_worker: list[str]):
        async with async_session_factory() as session:
            workers = [WorkerOrm(firstname=name) for name in new_worker]
            session.add_all(workers)
            await session.flush()
            await session.commit()

    @staticmethod
    async def select_workers():
        async with async_session_factory() as session:
            query = select(WorkerOrm)
            print(query.compile(compile_kwargs={"literal_binds": True}))
            res = await session.execute(query)
            result = res.scalars().all()
            print('id, firstname')
            for w in result:
                print(w.id, w.firstname)

    @staticmethod
    async def update_worker(worker_id: int, new_firstname: str):
        async with async_session_factory() as session:
            worker = await session.get(WorkerOrm, worker_id)
            worker.firstname = new_firstname
            await session.commit()

    @staticmethod
    async def insert_resumes():
        async with async_session_factory() as session:
            resume_1 = ResumesOrm(
                title="Python Junior Developer", compensation=50000, workload=Workload.fulltime, worker_id=1)
            resume_2 = ResumesOrm(
                title="Python Developer", compensation=150000, workload=Workload.fulltime, worker_id=1)
            resume_3 = ResumesOrm(
                title="Python Data Engineer", compensation=250000, workload=Workload.parttime, worker_id=2)
            resume_4 = ResumesOrm(
                title="Data Scientist", compensation=300000, workload=Workload.fulltime, worker_id=2)
            session.add_all([resume_1, resume_2, resume_3, resume_4])
            await session.commit()

    @staticmethod
    async def select_resumes_avg_compensation(like_language: str = "Python"):
        """
        SELECT
            id,
            workload,
            title,
            AVG(compensation)::int AS avg_comp
        FROM
            resumes
        WHERE
            title LIKE '%Python%' AND compensation > 50000
        GROUP BY
            id,
            title;
        """
        async with async_session_factory() as session:
            query = (
                select(
                    ResumesOrm.id,
                    ResumesOrm.title,
                    ResumesOrm.workload,
                    func.avg(ResumesOrm.compensation).cast(Integer).label("avg_compensation"),
                )
                .select_from(ResumesOrm)
                .filter(and_(
                    ResumesOrm.title.contains(like_language),
                    ResumesOrm.compensation > 40_000,
                ))
                .group_by(ResumesOrm.id, ResumesOrm.title, ResumesOrm.workload)
                .having(func.avg(ResumesOrm.compensation) > 70_000)
            )
            print(query.compile(compile_kwargs={"literal_binds": True}))
            res = await session.execute(query)
            result = res.all()
            print(result[0].avg_compensation)


    @staticmethod
    async def insert_additional_resumes():
        async with async_session_factory() as session:
            workers = [
                {"username": "Artem"},  # id 3
                {"username": "Roman"},  # id 4
                {"username": "Petr"},   # id 5
            ]
            resumes = [
                {"title": "Python программист", "compensation": 60000, "workload": "fulltime", "worker_id": 3},
                {"title": "Machine Learning Engineer", "compensation": 70000, "workload": "parttime", "worker_id": 3},
                {"title": "Python Data Scientist", "compensation": 80000, "workload": "parttime", "worker_id": 4},
                {"title": "Python Analyst", "compensation": 90000, "workload": "fulltime", "worker_id": 4},
                {"title": "Python Junior Developer", "compensation": 100000, "workload": "fulltime", "worker_id": 5},
            ]
            insert_workers = insert(WorkerOrm).values(workers)
            insert_resumes = insert(ResumesOrm).values(resumes)
            await session.execute(insert_workers)
            await session.execute(insert_resumes)
            await session.commit()

    @staticmethod
    async def join_cte_subquery_window_func():
        """
        WITH helper2 AS (
            SELECT *, compensation-avg_workload_compensation AS compensation_diff
            FROM
            (SELECT
                w.id,
                w.username,
                r.compensation,
                r.workload,
                avg(r.compensation) OVER (PARTITION BY workload)::int AS avg_workload_compensation
            FROM resumes r
            JOIN workers w ON r.worker_id = w.id) helper1
        )
        SELECT * FROM helper2
        ORDER BY compensation_diff DESC;
        """
        async with async_session_factory() as session:
            r = aliased(ResumesOrm)
            w = aliased(WorkerOrm)
            subq = (
                select(
                    r,
                    w,
                    func.avg(r.compensation).over(partition_by=r.workload).cast(Integer).label(
                        "avg_workload_compensation"),
                )
                # .select_from(r)
                .join(r, r.worker_id == w.id).subquery("helper1")
            )
            cte = (
                select(
                    subq.c.worker_id,
                    subq.c.firstname,
                    subq.c.compensation,
                    subq.c.workload,
                    subq.c.avg_workload_compensation,
                    (subq.c.compensation - subq.c.avg_workload_compensation).label("compensation_diff"),
                )
                .cte("helper2")
            )
            query = (
                select(cte)
                .order_by(cte.c.compensation_diff.desc())
            )

            res = await session.execute(query)
            result = res.all()
            print(f"{len(result)=}. {result=}")

