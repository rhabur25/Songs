from dataclasses import dataclass


@dataclass(slots=True)
class SongInfo:
	rank: int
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

	def to_db_dict(self) -> dict:
		return {
			"rank": self.rank,
			"title": self.title,
			"artist": self.artist,
			"peak": self.peak,
			"weeks_out": self.weeks_out,
		}
