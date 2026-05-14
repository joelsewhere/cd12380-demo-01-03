from airflow.sdk import dag, task

@dag
def airflow_dag():

    @task
    def task_1(ds):

        print(ds)

    task_1()

airflow_dag()