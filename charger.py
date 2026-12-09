import csv
from decimal import Decimal
from sqlalchemy.orm import Session
from modeles import engine, Base, Artist, Album, Genre, Track, Playlist, PlaylistTrack, InvoiceLine


# Petite fonction qui lit un CSV et renvoie ses lignes
# (chaque ligne est un dictionnaire : {"artist_id": "1", "name": "AC/DC"})
def lire_csv(nom):
    with open(f"data/{nom}.csv", encoding="utf-8") as fichier:
        return list(csv.DictReader(fichier))


# 1) On repart de zero : on supprime puis on recree les tableaux vides
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

# 2) On remplit les tableaux
with Session(engine) as session:

    for ligne in lire_csv("artists"):
        session.add(Artist(artist_id=int(ligne["artist_id"]), name=ligne["name"]))

    for ligne in lire_csv("albums"):
        session.add(Album(album_id=int(ligne["album_id"]), title=ligne["title"],
                          artist_id=int(ligne["artist_id"])))

    for ligne in lire_csv("genres"):
        session.add(Genre(genre_id=int(ligne["genre_id"]), name=ligne["name"]))

    for ligne in lire_csv("tracks"):
        session.add(Track(
            track_id=int(ligne["track_id"]),
            name=ligne["name"],
            album_id=int(ligne["album_id"]),
            genre_id=int(ligne["genre_id"]),
            composer=ligne["composer"] or None,        # case vide -> None (NULL)
            milliseconds=int(ligne["milliseconds"]),
            unit_price=Decimal(ligne["unit_price"]),
        ))

    for ligne in lire_csv("playlists"):
        session.add(Playlist(playlist_id=int(ligne["playlist_id"]), name=ligne["name"]))

    for ligne in lire_csv("playlist_track"):
        session.add(PlaylistTrack(playlist_id=int(ligne["playlist_id"]),
                                  track_id=int(ligne["track_id"])))

    for ligne in lire_csv("invoice_line"):
        session.add(InvoiceLine(
            invoice_line_id=int(ligne["invoice_line_id"]),
            invoice_id=int(ligne["invoice_id"]),
            track_id=int(ligne["track_id"]),
            unit_price=Decimal(ligne["unit_price"]),
            quantity=int(ligne["quantity"]),
        ))

    # 3) On valide : tout part dans la base d'un coup
    session.commit()

print("Chargement termine ! Le fichier chinook.db est cree.")
