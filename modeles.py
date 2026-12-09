from decimal import Decimal
from sqlalchemy import create_engine, String, ForeignKey, Numeric
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# La connexion : la base sera un fichier chinook.db dans le dossier ORM
engine = create_engine("sqlite:///chinook.db")


# Le "parent" de tous les modeles (on l'ecrit une seule fois)
class Base(DeclarativeBase):
    pass


# artists.csv : artist_id, name
class Artist(Base):
    __tablename__ = "artists"
    artist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


# albums.csv : album_id, title, artist_id
class Album(Base):
    __tablename__ = "albums"
    album_id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(160))
    artist_id: Mapped[int] = mapped_column(ForeignKey("artists.artist_id"))


# genres.csv : genre_id, name
class Genre(Base):
    __tablename__ = "genres"
    genre_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


# tracks.csv : track_id, name, album_id, genre_id, composer, milliseconds, unit_price
class Track(Base):
    __tablename__ = "tracks"
    track_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    album_id: Mapped[int] = mapped_column(ForeignKey("albums.album_id"))
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.genre_id"))
    composer: Mapped[str | None] = mapped_column(String(220))
    milliseconds: Mapped[int]
    unit_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))


# playlists.csv : playlist_id, name
class Playlist(Base):
    __tablename__ = "playlists"
    playlist_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


# playlist_track.csv : playlist_id, track_id (les 2 ensemble forment la cle)
class PlaylistTrack(Base):
    __tablename__ = "playlist_track"
    playlist_id: Mapped[int] = mapped_column(ForeignKey("playlists.playlist_id"), primary_key=True)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"), primary_key=True)


# invoice_line.csv : invoice_line_id, invoice_id, track_id, unit_price, quantity
class InvoiceLine(Base):
    __tablename__ = "invoice_line"
    invoice_line_id: Mapped[int] = mapped_column(primary_key=True)
    invoice_id: Mapped[int]
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"))
    unit_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    quantity: Mapped[int]
