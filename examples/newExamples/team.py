import unittest
from typing import List
from autosynth import synth, synth_start, synthdepend, specifies

# Player and Team refer to each other. autosynth synthesizes objects in order and an object can only depend on
# objects defined before it, so Player comes first and only relies on the one Team method named in its
# purpose statement; Team depends on Player. Tests that need both classes are a unittest spec on Team, which
# runs once both have been synthesized.


@synth()
class Player:
    """
    A player, who may belong to a team (any object with a get_teammates(player) method).

    >>> Player().get_team() is None
    True
    >>> Player().get_teammates()
    []
    """

    def __init__(self, team: 'Team' = None):
        """
        Purpose: Initialize a Player, optionally with a team (stored in the attribute `team`).
        """

    def get_team(self) -> 'Team':
        """
        Purpose: Returns the team of this player, or None.
        """

    def get_teammates(self) -> List['Player']:
        """
        Purpose: Returns the teammates of this player, which is team.get_teammates(self) for its team.
        If the player is not part of any team, returns an empty list.
        """


@synth()
@synthdepend(Player)
class Team:
    """
    A team: a captain and a list of players (the captain may or may not also be in that list).
    Players are compared by identity.

    >>> captain, p1, p2 = Player(), Player(), Player()
    >>> team = Team(captain, [p1, p2])
    >>> team.get_captain() is captain
    True
    >>> team.has_player(p1), team.has_player(Player())
    (True, False)
    >>> team.count_players()
    2
    >>> team.get_players() == [p1, p2]
    True
    >>> team.get_teammates(p1) == [captain, p2]
    True
    """

    def __init__(self, captain: Player, players: List[Player]):
        """
        Purpose: Initialize a Team with a captain and a list of players.
        """

    def get_captain(self) -> Player:
        """
        Purpose: Returns the captain of the team.
        """

    def has_player(self, player: Player) -> bool:
        """
        Purpose: Checks if the given player is the captain or in the list of players.
        """

    def count_players(self) -> int:
        """
        Purpose: Returns the number of players in the list of players.
        """

    def get_players(self) -> List[Player]:
        """
        Purpose: Returns the list of players.
        """

    def get_teammates(self, player: Player) -> List[Player]:
        """
        Purpose: Returns all team members (the captain first, then the players, each member once)
        except the given player.
        """


@specifies("Team")
class TestTeamPlayer(unittest.TestCase):
    def setUp(self):
        self.captain = Player()
        self.player1 = Player()
        self.player2 = Player()
        self.player3 = Player()

        self.empty_team = Team(self.captain, [])
        self.single_player_team = Team(self.captain, [self.captain])
        self.multi_player_team = Team(self.captain, [self.captain, self.player1, self.player2, self.player3])

        for player in (self.captain, self.player1, self.player2, self.player3):
            player.team = self.multi_player_team

    def test_has_player(self):
        self.assertFalse(self.empty_team.has_player(self.player1))
        self.assertTrue(self.single_player_team.has_player(self.captain))
        self.assertTrue(self.multi_player_team.has_player(self.player2))
        self.assertFalse(self.multi_player_team.has_player(Player()))

    def test_count_players(self):
        self.assertEqual(self.empty_team.count_players(), 0)
        self.assertEqual(self.single_player_team.count_players(), 1)
        self.assertEqual(self.multi_player_team.count_players(), 4)

    def test_get_teammates(self):
        teammates = self.multi_player_team.get_teammates(self.player1)
        self.assertNotIn(self.player1, teammates)
        self.assertEqual(teammates, [self.captain, self.player2, self.player3])

    def test_captain_teammates(self):
        self.assertEqual(self.multi_player_team.get_teammates(self.captain), [self.player1, self.player2, self.player3])

    def test_player_get_teammates(self):
        teammates = self.player2.get_teammates()
        self.assertEqual(teammates, [self.captain, self.player1, self.player3])

    def test_get_captain(self):
        self.assertIs(self.empty_team.get_captain(), self.captain)
        self.assertIs(self.multi_player_team.get_captain(), self.captain)

    def test_get_players(self):
        self.assertEqual(self.empty_team.get_players(), [])
        self.assertEqual(self.single_player_team.get_players(), [self.captain])
        self.assertEqual(self.multi_player_team.get_players(), [self.captain, self.player1, self.player2, self.player3])


synth_start()

if __name__ == '__main__':
    captain, alice, bob = Player(), Player(), Player()
    team = Team(captain, [alice, bob])
    alice.team = team
    print("alice's teammates:", len(alice.get_teammates()))  # 2
