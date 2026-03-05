from sqlmodel import Field, SQLModel


class SongInfo(SQLModel, table=True):
	__tablename__ = "songs_info"

	rank: int = Field(primary_key=True)
	title: str
	artist: str
	peak: int
	weeks_out: int

	@classmethod
	def from_csv_row(cls, row: dict) -> "SongInfo":
		return cls(
			rank=int(row["Rank"]),
			title=row["Title"].strip(),
			artist=row["Artist"].strip(),
			peak=int(row["Peak"]),
			weeks_out=int(row["Weeks Out"]),
		)
