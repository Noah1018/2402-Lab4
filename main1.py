from classes1 import Team, Driver

# your code here
def main():
    filename = "f1_points.csv"
    teams = {}

    with open(filename, 'r') as file:
        next(file)  # skip header
        for line in file:
            name, team_name, points = line.strip().split(',')
            points = int(points)
            driver = Driver(name, points)
            if team_name not in teams:
                teams[team_name] = Team(team_name)
            teams[team_name].add_driver(driver)

    # Sort teams by total points
    sorted_teams = sorted(teams.values(), reverse=True)
    for team in sorted_teams:
        print(team)



main()

