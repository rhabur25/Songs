import csv
from pathlib import Path

from sqlalchemy import text
from sqlmodel import Session, SQLModel, create_engine

from models import Extra, SongInfo


BASE_DIR = Path(__file__).resolve().parent
SONGS_INFO_CSV_PATH = BASE_DIR / "songs_info.csv"
EXTRA_CSV_PATH = BASE_DIR / "songs2.csv"
DB_PATH = BASE_DIR / "hot100.db"
ENGINE = create_engine(f"sqlite:///{DB_PATH}")


def create_tables() -> None:
	with Session(ENGINE) as session:
		session.exec(text("DROP TABLE IF EXISTS songs_info"))
		session.exec(text('DROP TABLE IF EXISTS "Extra"'))
		session.commit()

	SQLModel.metadata.create_all(ENGINE)


def load_song_info(csv_path: Path) -> list[SongInfo]:
	with csv_path.open(mode="r", encoding="utf-8", newline="") as csv_file:
		reader = csv.DictReader(csv_file)
		return [SongInfo.from_csv_row(row) for row in reader]


def load_extra(csv_path: Path) -> list[Extra]:
	with csv_path.open(mode="r", encoding="utf-8", newline="") as csv_file:
		reader = csv.DictReader(csv_file)
		return [Extra.from_csv_row(row) for row in reader]


def insert_song_info(songs: list[SongInfo]) -> None:
	with Session(ENGINE) as session:
		session.add_all(songs)
		session.commit()


def insert_extra(extra_rows: list[Extra]) -> None:
	with Session(ENGINE) as session:
		session.add_all(extra_rows)
		session.commit()


def main() -> None:
	if not SONGS_INFO_CSV_PATH.exists():
		raise FileNotFoundError(f"CSV not found: {SONGS_INFO_CSV_PATH}")
	if not EXTRA_CSV_PATH.exists():
		raise FileNotFoundError(f"CSV not found: {EXTRA_CSV_PATH}")

	songs = load_song_info(SONGS_INFO_CSV_PATH)
	extra_rows = load_extra(EXTRA_CSV_PATH)

	create_tables()
	insert_song_info(songs)
	insert_extra(extra_rows)

	print(f"Inserted {len(songs)} songs into {DB_PATH.name} (table: songs_info)")
	print(f"Inserted {len(extra_rows)} rows into {DB_PATH.name} (table: Extra)")


if __name__ == "__main__":
	main()
