def main():
    name = input("What's your name? ").strip().title()
    minutes = input("How long did you study for in minutes: ")
    problems = input("How many problems did you solve? ")
    hours = convert_to_hours(minutes)
    average = float(minutes) / float(problems)
    pace = hours * 6
    print_session(name, hours, problems, average, pace)

def convert_to_hours(minutes):
    return float(minutes) / 60

def print_session(name, hours, problems, average, pace):
    print("Name:", name)
    print(f"Studied: {hours:.2f} hours")
    print("Problems solved:", problems)
    print("Average", average, "minutes per problem")
    print("At this pace, 6 days a week:", pace, "hours per week")

main()