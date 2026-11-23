class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players
        self.wins = 0
        self.losses = 0
        self.draws = 0

class Match:
    def __init__(self, homeTeam, awayTeam, homeScore, awayScore):
        self.homeTeam = homeTeam
        self.awayTeam = awayTeam
        self.homeScore = homeScore
        self.awayScore = awayScore
    def __str__(self):
        return self.homeTeam + " " + self.homeScore + " - " + self.awayScore + " " + self.awayTeam

class League:
    def __init__(self, name):
        self.name = name
        self.teams = []
        self.matches = []

    def add_team(self, team):
        self.teams.append(team)

    def list_teams(self):
        for team in self.teams:
            print(team.name)

    def add_match(self, match):
        self.matches.append(match)

        if match.homeScore > match.awayScore:
            match.homeTeam.wins += 1
            match.awayTeam.losses += 1

        elif match.homeScore < match.awayScore:
            match.awayTeam.wins += 1
            match.homeTeam.losses += 1

        else:
            match.homeTeam.draws += 1
            match.awayTeam.draws += 1

    def print_table(self):
        print("Team | Wins | Losses | Draws")
        print("----------------------------")

        for team in self.teams:
            print(f"{team.name} | {team.wins} | {team.losses} | {team.draws}")

team1 = Team("A", ["Mark", "Aaron"])
team2 = Team("B", ["Noah", "Dar"])

m1 = Match(team1, team2, 3, 2)
m2 = Match(team1, team2, 1, 1)

league = League("League of Legends")
league.add_team(team1)
league.add_team(team2)
league.add_match(m1)
league.add_match(m2)

league.list_teams()
league.print_table()