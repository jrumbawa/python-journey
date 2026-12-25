def main():
    name = input("What's your name? ").strip().title()
    minutes = float(input("How long did you study for in minutes: "))
    problems = int(input("How many problems did you solve? "))
    hours = convert_to_hours(minutes)
    average = minutes / problems
    pace = hours * 6
    print_session(name, hours, problems, average, pace)
    print(pace_message(pace))

def convert_to_hours(minutes):
    return minutes / 60

def print_session(name, hours, problems, average, pace):
    print("Name:", name)
    print(f"Studied: {hours:.2f} hours")
    print("Problems solved:", problems)
    print(f"Average {average:.1f} minutes per problem")
    print(f"At this pace, 6 days a week: {pace:.2f} hours per week")

def pace_message(pace):
    if pace >= 25:
        return "Ahead of target"
    elif pace >= 20:
        return "On target"
    elif pace >= 12:
        return "Close, a bit more gets you there"
    else:
        return "Below target"

main()