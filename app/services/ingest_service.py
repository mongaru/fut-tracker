from sqlalchemy.orm import Session
import pandas as pd
from ..models import game_result as result_model


def ingest_csv(db: Session, file_path: str):
    # clear existing
    db.query(result_model.GameResult).delete()
    db.commit()
    df = pd.read_csv(file_path)
    # sanitize column names to match model attrs (replace spaces with underscores)
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
    # bulk insert
    records = df.to_dict(orient="records")
    objs = [result_model.GameResult(**r) for r in records]
    db.bulk_save_objects(objs)
    db.commit()
    return len(objs)
