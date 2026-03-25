import asyncio
import os
import sys

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
sys.path.insert(1, os.path.join(sys.path[0], '..'))

from queries.core import SyncCore, AsyncCore
from queries.orm import SyncORM, AsyncORM


# async def main():
#     #
#     # ========== SYNC ==========
#     # CORE
#     if "--core" in sys.argv and "--sync" in sys.argv:
#         SyncCore.create_tables()
#         SyncCore.insert_workers()
#         SyncCore.select_workers()
#         SyncCore.update_worker()
#         SyncCore.insert_resumes()
#         SyncCore.select_resumes_avg_comp()
#         SyncCore.insert_additional_resumes()
#         SyncCore.join_cte_subquery_window_func()
#
#     # ORM
#     elif "--orm" in sys.argv and "--sunc" in sys.argv:
#         SyncORM.create_tables()
#         SyncORM.insert_workers()
#         SyncORM.select_workers()
#         SyncORM.update_worker()
#         SyncORM.insert_resumes()
#         SyncORM.insert_additional_resume()
#         SyncORM.join_cte_subquery_window_func()
#         SyncORM.select_workers_with_join_relationship()
#         SyncORM.select_workers_with_lazy_relationship()
#         SyncORM.select_workers_with_select_in_relationship()
#
#
#     # ============== ASYNC ===================
#     # CORE
#     elif "--core" in sys.argv and "--async" in sys.argv:
#         await SyncCore.create_tables()
#         await SyncCore.insert_workers()
#         await SyncCore.select_workers()
#         await SyncCore.update_worker()
#         await SyncCore.insert_resumes()
#         await SyncCore.select_resumes_avg_comp()
#         await SyncCore.insert_additional_resumes()
#         await SyncCore.join_cte_subquery_window_func()
#
#     # ORM
#     elif "--orm" in sys.argv and "--async" in sys.argv:
#         await SyncORM.insert_workers()
#         await SyncORM.select_workers()
#         await SyncORM.update_worker()
#         await SyncORM.insert_resumes()
#         await SyncORM.insert_additional_resume()

