import csv
from pathlib import Path

from sqlalchemy import text
from sqlmodel import Session, SQLModel, create_engine

from models import SongInfo


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "songs_info.csv"
DB_PATH = BASE_DIR / "hot100.db"
ENGINE = create_engine(f"sqlite:///{DB_PATH}")


def create_table() -> None:
	with Session(ENGINE) as session:
		session.exec(text("DROP TABLE IF EXISTS songs_info"))
		session.commit()

	SQLModel.metadata.create_all(ENGINE)


def load_songs(csv_path: Path) -> list[SongInfo]:
	with csv_path.open(mode="r", encoding="utf-8", newline="") as csv_file:
		reader = csv.DictReader(csv_file)
		return [SongInfo.from_csv_row(row) for row in reader]


def insert_songs(songs: list[SongInfo]) -> None:
	with Session(ENGINE) as session:
		session.add_all(songs)
		session.commit()


def main() -> None:
	if not CSV_PATH.exists():
		raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

	songs = load_songs(CSV_PATH)

	create_table()
	insert_songs(songs)

	print(f"Inserted {len(songs)} songs into {DB_PATH.name} (table: songs_info)")


if __name__ == "__main__":
	main()
