import click
import pandas as pd
from sqlalchemy import create_engine

@click.command()
@click.option('--pg-user', default='postgres')
@click.option('--pg-pass', default='postgres')
@click.option('--pg-host', default='localhost')
@click.option('--pg-port', default=5433)
@click.option('--pg-db', default='ny_taxi')
@click.option('--target-table', default='tripe')
@click.option('--parquet-file', required=True)
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, target_table, parquet_file):
    engine = create_engine(
        f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}'
    )

    print("Reading parquet...")
    df = pd.read_parquet(parquet_file)

    print("Writing to Postgres...")
    df.to_sql(
        target_table,
        engine,
        if_exists='replace',
        index=False
    )

    print("DONE 🚀")

if __name__ == "__main__":
    run()
