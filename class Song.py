# Тема: магические методы len, iter.
#
# Создай класс Song:
# атрибуты: title, artist, duration в секундах.
#
# Создай класс Playlist
#
# хранит список песен
# add_song(song)
# remove_song(title)
# total_duration() возвращает общую длительность в секундах
# longest_song() возвращает самую длинную песню
# len возвращает количество песен
# iter позволяет пройтись по песням в цикле for
#
# Пример:
# for song in playlist:

print(song.title)
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration


class Playlist:
    def __init__(self):
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def remove_song(self, title):
        for song in self.songs:
            if song.title == title:
                self.songs.remove(song)


    def total_duration(self):
        summa = 0
        for song in self.songs:
            summa+=song.duration
        return summa


    def longest_song(self):
        if not self.songs:
            raise ValueError("Плейлист пуст")
        return max(self.songs, key=lambda song: song.duration)

    def __len__(self):
        return len(self.songs)

    def __iter__(self):
        return iter(self.songs)

playlist=Playlist()
song1 = Song("Lovely", "Billie Eilish", 200)
song2 = Song("Ocean Eyes", "Billie Eilish", 250)
song3 = Song("Summertime Sadness", "Lana Del Rey", 300)

playlist.add_song(song1)
playlist.add_song(song2)
playlist.add_song(song3)

print(len(playlist))

print(playlist.total_duration())
print(playlist.longest_song().title)

for song in playlist:
    print(song.title)

playlist.remove_song("Ocean Eyes")
print(len(playlist))
