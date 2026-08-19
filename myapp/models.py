from django.db import models

class GameType(models.Model):
    # Feilds for category/type (eg: action , strategy)
    name = models.CharField(max_length=100, unique= True)

    def __str__(self):
        #Dictates how this object is represented as a string (helpful in Admin Panel)
        return self.name

class Game(models.Model):
    # The title of the game 
    title = models.CharField(max_length = 200)

    #Foreign Key connects this game to a specific Gametype
    #on_delete = models.CASCADE means if a game type is deleted , its games are deleted

    game_type = models.ForeignKey(
        GameType,
        on_delete=models.CASCADE,
        related_name= 'games'
    )

    def __str__(self):
        return f"{self.title} ({self.game_type.name})"
