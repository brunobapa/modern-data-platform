from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'brunobapa',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'modern_data_platform_pipeline',
    default_args=default_args,
    description='Pipeline principal de dados integrando Ingestão, dbt e Qualidade',
    schedule_interval=timedelta(days=1),
    catchup=False,
) as dag:

    def run_ingestion():
        print("Iniciando ingestão de dados da API...")
        # Lógica de ingestão aqui
        pass

    ingest_task = PythonOperator(
        task_id='ingest_data',
        python_callable=run_ingestion,
    )

    validate_raw_task = BashOperator(
        task_id='validate_raw_data',
        bash_command='pytest /home/ubuntu/modern-data-platform/tests/test_raw_data.py',
    )

    dbt_run_task = BashOperator(
        task_id='dbt_run',
        bash_command='cd /home/ubuntu/modern-data-platform/dbt_project && dbt run',
    )

    dbt_test_task = BashOperator(
        task_id='dbt_test',
        bash_command='cd /home/ubuntu/modern-data-platform/dbt_project && dbt test',
    )

    ingest_task >> validate_raw_task >> dbt_run_task >> dbt_test_task
