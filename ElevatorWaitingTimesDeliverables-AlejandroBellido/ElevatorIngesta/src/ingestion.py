import tomli
import pandas as pd
import psycopg2
from typing import Dict, Any
import logging

def get_config() -> Dict[str, Any]:
    try:
        with open("config.toml", "rb") as f:
            return tomli.load(f)
    except FileNotFoundError:
        print("Error: 'config.toml' File not found.")
        exit(1)

def extract_data(conn, table_name: str) -> pd.DataFrame:
    """Read table data"""
    query = f"SELECT * FROM {table_name};"
    return pd.read_sql_query(query, con=conn)

def transform_data(demands_df: pd.DataFrame, standbys_df: pd.DataFrame) -> pd.DataFrame:
    """Basic Feature engineering """
    print("Feature Engineering...")

    # --- Demands ---
    demands_df = demands_df.copy()
    demands_df["at"] = pd.to_datetime(demands_df["at"], errors="coerce")
    demands_df["timestamp"] = demands_df["at"]
    demands_df["day_of_week"] = demands_df["at"].dt.day_name()
    demands_df["hour_of_day"] = demands_df["at"].dt.hour

    def get_shift(hour: int) -> int:
        if 6 <= hour <= 10:
            return 1
        elif 11 <= hour <= 16:
            return 2
        elif 17 <= hour <= 21:
            return 3
        else:
            return 4

    demands_df["shift"] = demands_df["hour_of_day"].apply(lambda h: get_shift(int(h)) if pd.notna(h) else 4)

    # --- Standbys ---
    st = standbys_df.copy()
    if "start_timestamp" not in st.columns and "at" in st.columns:
        st = st.rename(columns={"at": "start_timestamp"})
    if "end_timestamp" not in st.columns and "to" in st.columns:
        st = st.rename(columns={"to": "end_timestamp"})

    if "start_timestamp" in st.columns and "end_timestamp" in st.columns:
        st["start_timestamp"] = pd.to_datetime(st["start_timestamp"], errors="coerce")
        st["end_timestamp"] = pd.to_datetime(st["end_timestamp"], errors="coerce")
        st["duration_seconds"] = (st["end_timestamp"] - st["start_timestamp"]).dt.total_seconds()

    return demands_df

def load_data(df: pd.DataFrame, file_path: str):
    """Saving parquet """
    print(f"Saving in '{file_path}'...")
    df.to_parquet(file_path, engine="pyarrow", compression="snappy")
    print("Stored suiccefully.")

def conexion():
    try:
        config = get_config()
        db = config["database"]
        conn = psycopg2.connect(
            host=db["host"],
            user=db["user"],
            password=db["password"],
            dbname=db["dbname"],  # <-- FIX
            port=db["port"],
        )
        return conn
    except Exception as e:
        logging.error("Error connecting POSTGRESQL: %s", e)
        return None

def main():
    """ MAIN ETL: Postgres -> Transform -> Parquet."""
    cfg = get_config()
    paths = cfg["paths"]

    try:
        conn = conexion()
        if conn is None:
            raise RuntimeError("Cant open  a Postgres connection.")

        # Extract
        demands_df = extract_data(conn, "demand")
        standbys_df = extract_data(conn, "standby")

        # Transform
        processed_demands_df = transform_data(demands_df, standbys_df)

        # Load
        load_data(processed_demands_df, paths["processed_data"])
    except Exception as e:
        print(f"Error: {e}")
    finally:
        try:
            if conn: conn.close()
        except Exception:
            pass

if __name__ == "__main__":
    main()
