from SQL_.database import sync_engine, async_engine
from SQL_.models import metadata_obj, workers_table, Workload, ResumesOrm, WorkerOrm, resumes_table
from sqlalchemy import text, Insert, insert, select, update, func, Integer, and_
from sqlalchemy.orm import aliased


def get_123_sync():
    with sync_engine.connect() as conn:
        res = conn.execute(text('SELECT * FROM wallet;'))
        for i in res:
            print(i)


async def get_123_async():
    async with async_engine.connect() as conn:
        res = await conn.execute(text('SELECT * FROM wallet;'))
        for i in res:
            print(i)


class SyncCore:
    @staticmethod
    def create_tables():
        sync_engine.echo = True
        metadata_obj.drop_all(sync_engine)
        metadata_obj.create_all(sync_engine)
        sync_engine.echo = True

    @staticmethod
    def insert_workers():
        with sync_engine.connect() as conn:
            stmt = insert(workers_table).values(
                [
                    {"firstname": "Mykyta"},
                    {"firstname": "Pasha"},
                    {"firstname": "Ivan"}
                ]
            )
            conn.execute(stmt)
            conn.commit()

    @staticmethod
    def select_workers():
        with sync_engine.connect() as conn:
            query = select(workers_table) # SELECT * FROM workers
            result = conn.execute(query)
            workers = result.all()
            print(workers)

    @staticmethod
    def update_worker(worker_id: int, new_name: str):
        with sync_engine.connect() as conn:
            # stmt = text("UPDATE workers SET firstname=:firstname WHERE id=:id")
            # stmt = stmt.bindparams(firstname=new_name, id=worker_id)
            stmt = (
                update(workers_table)
                .values(firstname=new_name)
                .filter_by(id = worker_id)
            )
            conn.execute(stmt)
            conn.commit()

    @staticmethod
    def insert_resumes():
        with sync_engine.connect() as conn:
            resumes = [
                {"title": "Python Junior Developer", "compensation": 50000, "workload": Workload.fulltime, "worker_id": 1},
                {"title": "Python Разработчик", "compensation": 150000, "workload": Workload.fulltime, "worker_id": 1},
                {"title": "Python Data Engineer", "compensation": 250000, "workload": Workload.parttime, "worker_id": 2},
                {"title": "Data Scientist", "compensation": 300000, "workload": Workload.fulltime, "worker_id": 2},
            ]
            stmt = insert(resumes_table).values(resumes)
            conn.execute(stmt)
            conn.commit()

    @staticmethod
    def select_resumes_avg_comp(like_language: str = "Python"):
        """
        select workload, avg(compensation)::int as avg_compensation
        from resumes
        where title like '%Python%' and compensation > 40000
        group by workload
        having avg(compensation) > 70000
        """
        with sync_engine.connect() as conn:
            query = (
                select(
                    resumes_table.c.workload,
                    func.avg(resumes_table.c.compensation).cast(Integer).label("avg_comp")
                )
                .select_from(resumes_table)
                .filter(and_(
                    resumes_table.c.title.contains(like_language),
                    resumes_table.c.compensation > 40_000,
                ))
                .group_by(resumes_table.c.workload)
                .having(func.avg(resumes_table.c.compensation) > 70_000)
            )
            print(query.compile(compile_kwargs={"literal_binds": True}))
            res = conn.execute(query)
            result = res.all()
            print(result[0].avg_comp)


    @staticmethod
    def insert_additional_resumes():
        with sync_engine.connect() as conn:
            worker = [
                {"firstname": "Artem"},
                {"firstname": "Roman"},
                {"firstname": "Petr"},
            ]
            resumes = [
                {"title": "Python программист", "compensation": 60000, "workload": "fulltime", "worker_id": 3},
                {"title": "Machine Learning Engineer", "compensation": 70000, "workload": "parttime", "worker_id": 3},
                {"title": "Python Data Scientist", "compensation": 80000, "workload": "parttime", "worker_id": 4},
                {"title": "Python Analyst", "compensation": 90000, "workload": "fulltime", "worker_id": 4},
                {"title": "Python Junior Developer", "compensation": 100000, "workload": "fulltime", "worker_id": 5},
            ]
            insert_workers = insert(workers_table).values(worker)
            insert_resumes = insert(resumes_table).values(resumes)
            conn.execute(insert_workers)
            conn.execute(insert_resumes)
            conn.commit()

    @staticmethod
    def join_cte_subquery_window_func():
        """
        WITH helper2 AS (
            SELECT
                *, compensation - avg_comp AS comp_diff
            FROM
                (SELECT
                    w.id,
                    w.firstname,
                    r.compensation,
                    r.workload,
                    AVG(r.compensation) OVER (PARTITION BY workload)::int AS avg_comp
                FROM
                    resumes AS r
                JOIN
                    workers AS w ON w.id = r.id) AS helper1

        )
        SELECT * FROM helper2
        ORDER BY comp_diff DESC;
        """
        with sync_engine.connect() as conn:
            r = aliased(resumes_table)
            w = aliased(workers_table)
            subq = (
                select(
                    r,
                    w,
                    func.avg(r.c.compensation).over(partition_by=r.c.workload).cast(Integer).label("avg_comp"),
                )
                .join(r, r.id == w.id).subquery("helper1")
            )
            cte = (
                select(
                    subq.c.id,
                    subq.c.firstname,
                    subq.c.compensation,
                    subq.c.cworkload,
                    subq.c.avg_comp,
                    (subq.c.compensation - subq.c.avg_comp).label("comp_diff")
                )
                .cte("helper2")
            )
            quety = (
                select(cte)
                .oreder_by(cte.c.comp_diff.desc())
            )
            res = conn.execute(quety)
            result = res.all()
            print(f"{len(result)=}. {result=}")




class AsyncCore:

    @staticmethod
    async def create_tables():
        async with async_engine.begin() as conn:
            await conn.run_sync(metadata_obj.drop_all())
            await conn.run_sync(metadata_obj.create_all())

    @staticmethod
    async def insert_workers():
        async with async_engine.connect() as conn:
            stmt = insert(workers_table).values(
                [
                    {"firstname": "Jack"},
                    {"firstname": "Michael"},
                ]
            )
            await conn.execute(stmt)
            await conn.commit()

    @staticmethod
    async def update_workers(worker_id : int = 2, new_username: str = 'Misha'):
        async with async_engine.connect() as conn:
            stmt = (
                update(workers_table)
                .values(firstname=new_username)
                .filter_by(id=worker_id)
            )
            await conn.execute()
            await conn.commit()

    @staticmethod
    async def insert_resumes():
        async with sync_engine.connect() as conn:
            resumes = [
                {"title": "Python Junior Developer", "compensation": 50000, "workload": Workload.fulltime, "worker_id": 1},
                {"title": "Python Разработчик", "compensation": 150000, "workload": Workload.fulltime, "worker_id": 1},
                {"title": "Python Data Engineer", "compensation": 250000, "workload": Workload.parttime, "worker_id": 2},
                {"title": "Data Scientist", "compensation": 300000, "workload": Workload.fulltime, "worker_id": 2},
            ]
            stmt = insert(resumes_table).values(resumes)
            await conn.execute(stmt)
            await conn.commit()

    @staticmethod
    async def select_resumes_avg_comp(like_language: str = "Python"):
        """
        select workload, avg(compensation)::int as avg_compensation
        from resumes
        where title like '%Python%' and compensation > 40000
        group by workload
        having avg(compensation) > 70000
        """
        async with async_engine.connect() as conn:
            query = (
                select(
                    resumes_table.c.workload,
                    func.avg(resumes_table.c.compensation).cast(Integer).label("avg_comp"),
                )
                .select_from(resumes_table)
                .filter(and_(
                    resumes_table.c.title.contains(like_language),
                    resumes_table.c.compensation > 40000,
                ))
                .group_by(resumes_table.c.workload)
                .having(func.avg(resumes_table.c.compensation) > 70000)
            )
            print(query.compile(compile_kwargs={"literal_binds": True}))
            res = await conn.execute(query)
            results = res.all()
            print(results[0].avg_comp)

    @staticmethod
    async def insert_additional_resumes():
        async with async_engine.connect() as conn:
            workers = [
                {"username": "Artem"},  # id 3
                {"username": "Roman"},  # id 4
                {"username": "Petr"},  # id 5
            ]
            resumes = [
                {"title": "Python программист", "compensation": 60000, "workload": "fulltime", "worker_id": 3},
                {"title": "Machine Learning Engineer", "compensation": 70000, "workload": "parttime", "worker_id": 3},
                {"title": "Python Data Scientist", "compensation": 80000, "workload": "parttime", "worker_id": 4},
                {"title": "Python Analyst", "compensation": 90000, "workload": "fulltime", "worker_id": 4},
                {"title": "Python Junior Developer", "compensation": 100000, "workload": "fulltime", "worker_id": 5},
            ]
            insert_workers = insert(workers_table).values(workers)
            insert_resumes = insert(resumes_table).values(resumes)
            await conn.execute(insert_resumes)
            await conn.execute(insert_resumes)
            await conn.commit()

    @staticmethod
    async def join_cte_subquery_window_func():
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
            JOIN workers AS w ON r.worker_id = w.id) helper1
        )
        SELECT * FROM helper2
        ORDER BY compensation_diff DESC;
        """
        async with async_engine.connect() as conn:
            r = aliased(resumes_table)
            w = aliased(workers_table)
            subq = (
                select(
                    r,
                    w,
                    func.avg(r.c.compensation).over(partition_by=r.c.workload).cast(Integer).label(
                        "avg_comp"),
                )
                # .select_from(r)
                .join(r, r.c.id == w.c.id).subquery("helper1")
            )
            cte = (
                select(
                    subq.c.id,
                    subq.c.firstname,
                    subq.c.compensation,
                    subq.c.workload,
                    subq.c.avg_comp,
                    (subq.c.compensation - subq.c.avg_comp).label("diff"),
                )
                .cte("helper2")
            )
            query = (
                select(cte)
                .order_by(cte.c.diff.desc())
            )

            res = await conn.execute(query)
            result = res.all()
            print(f"{len(result)=}. {result=}")
