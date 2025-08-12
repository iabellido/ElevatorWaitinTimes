# test_ingestion.py
import os
import csv
from pathlib import Path
from datetime import datetime
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
import pandas as pd

import ingestion as ing

from demand import router as demand_router, demandModel
from standby import router as standby_router, standbyModel

# ==== Helpers ================================================================

CSV_PATH = Path("../data/data.csv")

def _disable_token(monkeypatch):
    """Token Disable to sart the test"""
    import demand as demand_mod
    import standby as standby_mod

    def fake_get(section, key):
        if section == "seguridad" and key == "tokenhabilitado":
            return "NO"
        return ""
    monkeypatch.setattr(demand_mod.config, "get", fake_get)
    monkeypatch.setattr(standby_mod.config, "get", fake_get)

def _count(table: str) -> int:
    conn = ing.conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(f"SELECT COUNT(*) FROM {table};")
            return cur.fetchone()[0]
    finally:
        conn.close()

def _infer_shift(dt: datetime) -> int:
    h = dt.hour
    if 6 <= h <= 10: return 1
    if 11 <= h <= 16: return 2
    if 17 <= h <= 21: return 3
    return 4

def _parse_dt(s: str) -> datetime:
    # Supports ISO or YYYY-MM-DD
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return datetime.strptime(s, "%Y-%m-%d")

def _to_date_str(dt: datetime) -> str:
    return dt.date().isoformat()  # YYYY-MM-DD

def _delete_inserted(rows_pk):
    """Delete only the test data."""
    if not rows_pk:
        return
    conn = ing.conexion()
    try:
        with conn:
            with conn.cursor() as cur:
                for table, day, shift, at in rows_pk:
                    try:
                        cur.execute(
                            f'DELETE FROM {table} WHERE dayoftheweek=%s AND shift=%s AND at=%s;',
                            (day, shift, at),
                        )
                    except Exception:
                        pass
    finally:
        conn.close()

# ==== App y fixtures =========================================================

@pytest.fixture(scope="session")
def test_app():
    app = FastAPI()
    app.include_router(demand_router)   # /elevator/demand/
    app.include_router(standby_router)  # /elevator/standby/
    return app

@pytest.fixture()
def client(test_app, monkeypatch):
    _disable_token(monkeypatch)
    return TestClient(test_app)

@pytest.fixture(autouse=True)
def clean_db_before_after():
    """Clean before and after each test. Only data test """
    inserted = []
    yield inserted
    _delete_inserted(inserted)

# ==== Tests ==================================================================

def test_transform_data_unit():
    """Unit: Dowsn't require an API."""
    demands_df = pd.DataFrame([
        {"at": "2024-01-01T08:00:00", "floor": 5},  # 08:00 -> shift depends on get_shift
        {"at": "2024-01-01T20:00:00", "floor": 1},  # 20:00 -> shift afternoon
    ])
    standbys_df = pd.DataFrame([
        {"start_timestamp": "2024-01-01T08:00:00",
         "end_timestamp": "2024-01-01T08:05:30",
         "floor": 5}
    ])
    out = ing.transform_data(demands_df.copy(), standbys_df.copy())
    assert "shift" in out.columns
    assert len(out["shift"]) == 2

def test_load_data_creates_parquet(tmp_path):
    """Unit: Parquet creation veritfication."""
    df = pd.DataFrame({"a": [1, 2, 3]})
    file_path = tmp_path / "test.parquet"
    ing.load_data(df, str(file_path))
    assert file_path.exists()

def test_get_config_error(monkeypatch):
    """Unit: config.toml not found simulation."""
    def mock_open(*args, **kwargs):
        raise FileNotFoundError
    monkeypatch.setattr("builtins.open", mock_open)
    with pytest.raises(SystemExit):
        ing.get_config()

@pytest.mark.integration
def test_csv_as_elevator_posts_then_ingestion(client, tmp_path, monkeypatch, clean_db_before_after):
    """E2E: POST al API, and  DB verification. ingestion.main() Execution  and  parquet validation."""
    assert CSV_PATH.exists(), "CSV not found"

    before_demand = _count("demand")
    before_standby = _count("standby")

    inserted_pks = clean_db_before_after  # shared list for cleanup

    # 1) Read CSV and POST each row to the proper endpoint
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # detect standby vs demand
            is_standby = ("seconds" in row and row["seconds"] not in (None, "", "0")) or \
                         ("to" in row and row["to"]) or \
                         ("end_timestamp" in row and row["end_timestamp"])

            if is_standby:
                at_raw = row.get("at") or row.get("start") or row.get("start_timestamp")
                to_raw = row.get("to") or row.get("end_timestamp") or row.get("end")
                if not at_raw or not to_raw:
                    continue
                at_dt = _parse_dt(at_raw)
                to_dt = _parse_dt(to_raw)
                day = at_dt.weekday()
                shift = _infer_shift(at_dt)
                payload = standbyModel(
                    dayoftheweek=day,
                    shift=shift,
                    at=_to_date_str(at_dt),
                    to=_to_date_str(to_dt),
                    seconds=int(row.get("seconds") or (to_dt - at_dt).total_seconds()),
                    floor=int(row.get("floor", 0) or 0),
                ).dict()
                r = client.post("/elevator/standby/", json=payload)
                assert r.status_code == 200, r.text
                inserted_pks.append(("standby", day, shift, payload["at"]))
            else:
                at_raw = row.get("at")
                if not at_raw:
                    continue
                at_dt = _parse_dt(at_raw)
                day = at_dt.weekday()
                shift = _infer_shift(at_dt)
                payload = demandModel(
                    dayoftheweek=day,
                    shift=shift,
                    at=_to_date_str(at_dt),
                    floor=int(row.get("floor", 0) or 0),
                ).dict()
                r = client.post("/elevator/demand/", json=payload)
                assert r.status_code == 200, r.text
                inserted_pks.append(("demand", day, shift, payload["at"]))

    # 2) DB rows increased
    after_demand = _count("demand")
    after_standby = _count("standby")
    assert after_demand >= before_demand
    assert after_standby >= before_standby

    # 3) ingestion.main() with “fake” config
    out_path = tmp_path / "out.parquet"
    fake_cfg = {
        "database": {
            "host": os.getenv("PGHOST"),
            "port": int(os.getenv("PGPORT", "5432")),
            "user": os.getenv("PGUSER"),
            "password": os.getenv("PGPASSWORD"),
            "dbname": os.getenv("PGDATABASE"),
        },
        "paths": {
            "processed_data": str(out_path)
        }
    }
    monkeypatch.setattr(ing, "get_config", lambda: fake_cfg)

    ing.main()

    # 4) Parquet generated
    assert out_path.exists()
    df = pd.read_parquet(out_path)
    assert not df.empty
