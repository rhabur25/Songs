import csv
import sqlite3
from pathlib import Path

from models import SongInfo


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "songs_info.csv"
DB_PATH = BASE_DIR / "hot100.db"


def create_table(connection: sqlite3.Connection) -> None:
	connection.execute("DROP TABLE IF EXISTS songs_info")
	connection.execute(
		"""
		CREATE TABLE songs_info (
			rank INTEGER PRIMARY KEY,
			title TEXT NOT NULL,
			artist TEXT NOT NULL,
			peak INTEGER NOT NULL,
			weeks_out INTEGER NOT NULL
		)
		"""
	)


def load_songs(csv_path: Path) -> list[SongInfo]:
	with csv_path.open(mode="r", encoding="utf-8", newline="") as csv_file:
		reader = csv.DictReader(csv_file)
		return [SongInfo.from_csv_row(row) for row in reader]


def insert_songs(connection: sqlite3.Connection, songs: list[SongInfo]) -> None:
	connection.execute("DELETE FROM songs_info")
	connection.executemany(
		"""
		INSERT INTO songs_info (rank, title, artist, peak, weeks_out)
		VALUES (:rank, :title, :artist, :peak, :weeks_out)
		""",
		[song.to_db_dict() for song in songs],
	)


def main() -> None:
	if not CSV_PATH.exists():
		raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

	songs = load_songs(CSV_PATH)

	with sqlite3.connect(DB_PATH) as connection:
		create_table(connection)
		insert_songs(connection, songs)
		connection.commit()

	print(f"Inserted {len(songs)} songs into {DB_PATH.name} (table: songs_info)")


if __name__ == "__main__":
	main()
