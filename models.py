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


class Extra(SQLModel, table=True):
	__tablename__ = "Extra"

	id: int | None = Field(default=None, primary_key=True)
	title: str
	artist: str
	lw: str
	debut_spot: str
	debut_date: str

	@classmethod
	def from_csv_row(cls, row: dict) -> "Extra":
		return cls(
			title=row["Title"].strip(),
			artist=row["Artist"].strip(),
			lw=row["LW"].strip(),
			debut_spot=row["Debut Spot"].strip(),
			debut_date=row["Debut Date"].strip(),
		)
