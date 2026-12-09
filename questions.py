# questions.py
# Les 12 questions du TP Chinook : une fonction par question.
# À lancer APRÈS charger.py (la base chinook.db doit exister).

from sqlalchemy import select, func
from sqlalchemy.orm import Session
from modeles import engine, Artist, Album, Genre, Track, Playlist, PlaylistTrack, InvoiceLine


# 1. Tous les artistes, par ordre alphabétique
def q1_artistes_alphabetique(session):
    requete = select(Artist).order_by(Artist.name)
    return session.scalars(requete).all()


# 2. Les artistes dont le nom commence par « A »
def q2_artistes_commencant_par_a(session):
    requete = select(Artist).where(Artist.name.like("A%")).order_by(Artist.name)
    return session.scalars(requete).all()


# 3. Les 10 morceaux les plus longs : nom + durée en minutes
def q3_morceaux_plus_longs(session):
    minutes = Track.milliseconds / 60000.0
    requete = (
        select(Track.name, minutes)
        .order_by(Track.milliseconds.desc())
        .limit(10)
    )
    return session.execute(requete).all()


# 4. Nombre de morceaux par genre, du plus fourni au moins fourni
def q4_morceaux_par_genre(session):
    nombre = func.count(Track.track_id)
    requete = (
        select(Genre.name, nombre)
        .join(Track, Track.genre_id == Genre.genre_id)
        .group_by(Genre.genre_id)
        .order_by(nombre.desc())
    )
    return session.execute(requete).all()


# 5. Durée moyenne d'un morceau, en minutes
def q5_duree_moyenne(session):
    requete = select(func.avg(Track.milliseconds) / 60000.0)
    return session.scalar(requete)


# 6. Tous les albums de l'artiste « Queen »
def q6_albums_de_queen(session):
    requete = (
        select(Album)
        .join(Artist, Album.artist_id == Artist.artist_id)
        .where(Artist.name == "Queen")
    )
    return session.scalars(requete).all()


# 7. Les 10 artistes qui ont le plus d'albums, avec ce nombre
def q7_artistes_plus_albums(session):
    nombre = func.count(Album.album_id)
    requete = (
        select(Artist.name, nombre)
        .join(Album, Album.artist_id == Artist.artist_id)
        .group_by(Artist.artist_id)
        .order_by(nombre.desc())
        .limit(10)
    )
    return session.execute(requete).all()


# 8. Les 5 albums les plus longs (somme des durées de leurs morceaux)
def q8_albums_plus_longs(session):
    duree_totale = func.sum(Track.milliseconds) / 60000.0
    requete = (
        select(Album.title, duree_totale)
        .join(Track, Track.album_id == Album.album_id)
        .group_by(Album.album_id)
        .order_by(duree_totale.desc())
        .limit(5)
    )
    return session.execute(requete).all()


# 9. Nombre total de morceaux d'« Iron Maiden », tous albums confondus
def q9_morceaux_iron_maiden(session):
    requete = (
        select(func.count(Track.track_id))
        .join(Album, Track.album_id == Album.album_id)
        .join(Artist, Album.artist_id == Artist.artist_id)
        .where(Artist.name == "Iron Maiden")
    )
    return session.scalar(requete)


# 10. Les morceaux de la playlist « Brazilian Music »
def q10_playlist_brazilian_music(session):
    requete = (
        select(Track)
        .join(PlaylistTrack, PlaylistTrack.track_id == Track.track_id)
        .join(Playlist, PlaylistTrack.playlist_id == Playlist.playlist_id)
        .where(Playlist.name == "Brazilian Music")
    )
    return session.scalars(requete).all()


# 11. Les 5 genres qui rapportent le plus (revenu = prix unitaire × quantité)
def q11_genres_plus_rentables(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity)
    requete = (
        select(Genre.name, revenu)
        .join(Track, Track.genre_id == Genre.genre_id)
        .join(InvoiceLine, InvoiceLine.track_id == Track.track_id)
        .group_by(Genre.genre_id)
        .order_by(revenu.desc())
        .limit(5)
    )
    return session.execute(requete).all()


# 12. Les 5 artistes qui rapportent le plus
def q12_artistes_plus_rentables(session):
    revenu = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity)
    requete = (
        select(Artist.name, revenu)
        .join(Album, Album.artist_id == Artist.artist_id)
        .join(Track, Track.album_id == Album.album_id)
        .join(InvoiceLine, InvoiceLine.track_id == Track.track_id)
        .group_by(Artist.artist_id)
        .order_by(revenu.desc())
        .limit(5)
    )
    return session.execute(requete).all()


# ----------------------------------------------------------------------
# Programme principal : on appelle chaque fonction et on affiche le résultat
# ----------------------------------------------------------------------
if __name__ == "__main__":
    with Session(engine) as session:

        print("\n1. Artistes par ordre alphabétique (les 10 premiers sur", end=" ")
        artistes = q1_artistes_alphabetique(session)
        print(len(artistes), ")")
        for a in artistes[:10]:
            print("  ", a.name)

        print("\n2. Artistes commençant par A")
        for a in q2_artistes_commencant_par_a(session):
            print("  ", a.name)

        print("\n3. Les 10 morceaux les plus longs")
        for nom, minutes in q3_morceaux_plus_longs(session):
            print(f"   {minutes:6.2f} min  {nom}")

        print("\n4. Nombre de morceaux par genre")
        for genre, nombre in q4_morceaux_par_genre(session):
            print(f"   {nombre:5}  {genre}")

        print("\n5. Durée moyenne d'un morceau")
        print(f"   {q5_duree_moyenne(session):.2f} min")

        print("\n6. Albums de Queen")
        for album in q6_albums_de_queen(session):
            print("  ", album.title)

        print("\n7. Les 10 artistes avec le plus d'albums")
        for nom, nombre in q7_artistes_plus_albums(session):
            print(f"   {nombre:3}  {nom}")

        print("\n8. Les 5 albums les plus longs")
        for titre, minutes in q8_albums_plus_longs(session):
            print(f"   {minutes:7.1f} min  {titre}")

        print("\n9. Nombre de morceaux d'Iron Maiden")
        print("  ", q9_morceaux_iron_maiden(session))

        print("\n10. Morceaux de la playlist Brazilian Music")
        for morceau in q10_playlist_brazilian_music(session):
            print("  ", morceau.name)

        print("\n11. Les 5 genres qui rapportent le plus")
        for genre, revenu in q11_genres_plus_rentables(session):
            print(f"   {revenu:7.2f} €  {genre}")

        print("\n12. Les 5 artistes qui rapportent le plus")
        for nom, revenu in q12_artistes_plus_rentables(session):
            print(f"   {revenu:7.2f} €  {nom}")
