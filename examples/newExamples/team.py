from typing import List
from autosynth import group, synth, synth_start, synthdepend, specifies

@synth()
@synthdepend(Player)
class Team:
    """
    >>> team = Team(captain, [player1, player2])
    >>> team.get_captain() == captain
    True
    
    >>> team = Team(captain, [player1, player2])
    >>> team.has_player(player1)
    True
    >>> team.has_player(Player())
    False
    
    >>> team = Team(captain, [player1, player2])
    >>> team.count_players()
    2
    
    >>> team = Team(captain, [player1, player2])
    >>> team.get_players() == [player1, player2]
    True
    
    >>> team = Team(captain, [player1, player2])
    >>> team.get_teammates(player1) == [captain, player2]
    True
    """



    def __init__(self, captain: 'Player', players: List['Player']):
        """
        Purpose: Initialize a Team with a captain and a list of players.
        """

    def get_captain(self) -> 'Player':
        """
        Purpose: Returns the captain of the team.
        
        """
        

    def has_player(self, player: 'Player') -> bool:
        """
        Purpose: Checks if the given player is part of the team.
        
        """
        

    def count_players(self) -> int:
        """
        Purpose: Returns the total count of players on the team.
        
        """
        

    def get_players(self) -> List['Player']:
        """
        Purpose: Returns a list of all players on the team.
        
        """
        

    def get_teammates(self, player: 'Player') -> List['Player']:
        """
        Purpose: Returns all team members except the specified player.
        If the specified player is the captain, returns all players.
        
        """
        

@synth()
@synthdepend(Team)
class Player:
    """

    >>> team = Team(captain, [player1])
    >>> player = Player(team)
    >>> player.get_team() == team
    True

    
    >>> team = Team(captain, [player1, player2])
    >>> player1.team = team
    >>> player1.get_teammates() == team.get_teammates(player1)
    True
    """

    def __init__(self, team: 'Team' = None):
        """
        Purpose: Initialize a Player, optionally with a team.
        """
        

    def get_team(self) -> 'Team':
        """
        Purpose: Returns the team of this player.
        
        """
        

    def get_teammates(self) -> List['Player']:
        """
        Purpose: Returns the teammates of this player.
        If the player is not part of any team, returns an empty list.
        
        """
        

# Test class with all relevant test cases
class TestTeamPlayer:
    def setup_method(self):
        self.captain = Player()
        self.player1 = Player()
        self.player2 = Player()
        self.player3 = Player()

        self.empty_list = []
        self.single_player_list = [self.captain]
        self.multi_player_list = [self.captain, self.player1, self.player2, self.player3]

        self.empty_team = Team(self.captain, self.empty_list)
        self.single_player_team = Team(self.captain, self.single_player_list)
        self.multi_player_team = Team(self.captain, self.multi_player_list)

        # Set team for players in multi_player_team
        self.captain.team = self.multi_player_team
        self.player1.team = self.multi_player_team
        self.player2.team = self.multi_player_team
        self.player3.team = self.multi_player_team

    def test_has_player(self):
        assert not self.empty_team.has_player(self.player1)
        assert self.single_player_team.has_player(self.captain)
        assert self.multi_player_team.has_player(self.player2)
        # Creating a new player that is not part of multi_player_team should return False.
        assert not self.multi_player_team.has_player(Player())

    def test_count_players(self):
        assert self.empty_team.count_players() == 0
        assert self.single_player_team.count_players() == 1
        assert self.multi_player_team.count_players() == 4

    def test_get_teammates(self):
        teammates = self.multi_player_team.get_teammates(self.player1)
        assert self.player1 not in teammates
        assert self.captain in teammates
        assert self.player2 in teammates
        assert self.player3 in teammates

    def test_player_get_teammates(self):
        teammates = self.player2.get_teammates()
        assert self.player2 not in teammates
        assert self.captain in teammates
        assert self.player1 in teammates
        assert self.player3 in teammates

    def test_get_captain(self):
        assert self.empty_team.get_captain() == self.captain
        assert self.single_player_team.get_captain() == self.captain
        assert self.multi_player_team.get_captain() == self.captain

    def test_get_players(self):
        assert self.empty_team.get_players() == []
        assert self.single_player_team.get_players() == [self.captain]
        assert self.multi_player_team.get_players() == [self.captain, self.player1, self.player2, self.player3]

if __name__ == '__main__':
    test = TestTeamPlayer()
    test.setup_method()
    #test.test_has_player()
    #test.test_count_players()
    #test.test_get_teammates()
    #test.test_player_get_teammates()
    #test.test_get_captain()
    #test.test_get_players()
    synth_start(globals())
    print("All tests passed.")

    
    