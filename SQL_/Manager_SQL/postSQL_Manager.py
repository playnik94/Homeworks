import psycopg2
import logging

db_params = {'host': 'localhost',
             'database': 'postgres',
             'user': 'postgres',
             'password': '1243'
             }



logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class DatabaseManager:
    def __init__(self, host, database, user, password):
        self.db_params = {
            'host': host,
            'database': database,
            'user': user,
            'password': password
        }
        self.conn = None

    def __enter__(self):

        try:
            self.conn = psycopg2.connect(**self.db_params)
            logging.info("Connected to PostgreSQL database.")
            return self
        except psycopg2.Error as e:
            logging.error(f"Error connecting to PostgreSQL: {e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):

        if self.conn:
            self.conn.close()
            logging.info("PostgreSQL connection closed.")
        return False

    def execute_query(self, query, params=None, fetch_results=True, commit=False):
        """
        Выполняет SQL-запрос.
        :param query: SQL-запрос строка.
        :param params: Кортеж или список параметров для запроса (для параметризованных запросов).
        :param fetch_results: True, если ожидаются результаты (для SELECT).
        :param commit: True, если нужно зафиксировать изменения (для INSERT/UPDATE/DELETE).
        :return: Список кортежей с результатами запроса, если fetch_results=True, иначе None.
        """
        if not self.conn:
            logging.error("No active database connection.")
            return None

        try:
            with self.conn.cursor() as cursor:
                cursor.execute(query, params)

                if commit:
                    self.conn.commit()
                    logging.info("Transaction committed.")

                if fetch_results:
                    results = cursor.fetchall()
                    logging.debug(f"Fetched {len(results)} rows.")
                    return results
                else:
                    return None
        except psycopg2.Error as e:
            if self.conn:
                self.conn.rollback()
                logging.warning("Transaction rolled back due to error.")
            logging.error(f"Error executing query: {e}")
            return None


def manage(db, request, commit=None):
    try:
        with DatabaseManager(**db) as db_manager:
            current = db_manager.execute_query(request, commit=commit)
            if current:
                print('\n -------- Current table ---------')
                for row in current:
                    print(row)
    except Exception as e:
        print(f"An unhandled error occurred: {e}")



manage(db_params, '''SELECT * FROM wallet; ''')