from pathlib import Path
from collections import defaultdict
import heapq
import csv
import time
from difflib import get_close_matches


DATASET_FOLDER = Path("Dataset")
RAILWAY_FILE = DATASET_FOLDER / "activity_1_4_railway_network.csv"
OUTPUT_FILE = "activity_1_4_output.txt"


def load_railway_network(file_path):
    """
    Loads the railway network from CSV.

    Supported formats:
    station1, station2, cost
    station1, station2, cost, time

    If the file only contains one weight, the same value is used for
    both cost and journey time.
    """
    graph = defaultdict(list)

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if not row or len(row) < 3:
                continue

            station_a = row[0].strip()
            station_b = row[1].strip()

            try:
                cost = float(row[2].strip())

                if len(row) >= 4 and row[3].strip():
                    journey_time = float(row[3].strip())
                else:
                    journey_time = cost

            except ValueError:
                # Skips header or invalid rows
                continue

            # The railway connections are treated as two-way connections.
            graph[station_a].append((station_b, cost, journey_time))
            graph[station_b].append((station_a, cost, journey_time))

    return graph


def normalise_station_name(user_input, stations):
    """
    Matches station names case-insensitively.
    Returns the correct station name from the graph if found.
    """
    user_input = user_input.strip().lower()

    for station in stations:
        if station.lower() == user_input:
            return station

    return None


def suggest_station_names(user_input, stations):
    """
    Suggests similar station names if the user enters an incorrect name.
    This is an extra feature for better user experience.
    """
    station_lookup = {station.lower(): station for station in stations}
    lower_station_names = list(station_lookup.keys())

    matches = get_close_matches(
        user_input.strip().lower(),
        lower_station_names,
        n=5,
        cutoff=0.45
    )

    return [station_lookup[match] for match in matches]


def dijkstra_search(graph, start_station, destination_station, search_type):
    """
    Uses Dijkstra's algorithm to find either:
    - the cheapest route using cost
    - the fastest route using journey time
    """
    priority_queue = [(0, start_station, [start_station])]
    best_distance = {start_station: 0}

    while priority_queue:
        total_weight, current_station, route = heapq.heappop(priority_queue)

        if current_station == destination_station:
            return total_weight, route

        if total_weight > best_distance.get(current_station, float("inf")):
            continue

        for neighbour, cost, journey_time in graph[current_station]:
            if search_type == "cost":
                weight = cost
            else:
                weight = journey_time

            new_total = total_weight + weight

            if new_total < best_distance.get(neighbour, float("inf")):
                best_distance[neighbour] = new_total
                new_route = route + [neighbour]
                heapq.heappush(priority_queue, (new_total, neighbour, new_route))

    return None, []


def write_search_result(start, destination, option, total, route, search_time):
    """
    Saves the most recent search result to an output file.
    """
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("Activity 1.4 Train Ticket Search Result\n")
        file.write("---------------------------------------\n")
        file.write(f"Departure station: {start}\n")
        file.write(f"Destination station: {destination}\n")
        file.write(f"Search option: {option}\n")

        if route:
            if option == "cost":
                file.write(f"Cheapest total cost: {total:g}\n")
            else:
                file.write(f"Fastest total journey time: {total:g} minutes\n")

            file.write("Route:\n")
            file.write(" -> ".join(route))
            file.write("\n")
        else:
            file.write("No route found.\n")

        file.write(f"Search execution time: {search_time:.6f} seconds\n")


def show_sample_stations(stations):
    """
    Displays a small sample of valid stations to help the user.
    """
    print("Sample station names:")
    for station in stations[:20]:
        print(f"- {station}")
    print()


def main():
    if not RAILWAY_FILE.exists():
        print(f"Error: Cannot find railway file: {RAILWAY_FILE}")
        return

    graph = load_railway_network(RAILWAY_FILE)
    stations = sorted(graph.keys())

    print("Activity 1.4 Train Ticket Search")
    print("--------------------------------")
    print(f"Railway file: {RAILWAY_FILE}")
    print(f"Stations loaded: {len(stations)}")
    print(f"Direct connections loaded: {sum(len(v) for v in graph.values()) // 2}")
    print()

    show_sample_stations(stations)

    departure_input = input("Enter departure station: ")
    destination_input = input("Enter destination station: ")

    departure_station = normalise_station_name(departure_input, stations)
    destination_station = normalise_station_name(destination_input, stations)

    if departure_station is None:
        print(f"\nStation not found: {departure_input}")
        suggestions = suggest_station_names(departure_input, stations)

        if suggestions:
            print("Did you mean:")
            for station in suggestions:
                print(f"- {station}")
        return

    if destination_station is None:
        print(f"\nStation not found: {destination_input}")
        suggestions = suggest_station_names(destination_input, stations)

        if suggestions:
            print("Did you mean:")
            for station in suggestions:
                print(f"- {station}")
        return

    print()
    print("Choose search option:")
    print("1. Cheapest route")
    print("2. Fastest route")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        search_type = "cost"
        option_name = "Cheapest route"
    elif choice == "2":
        search_type = "time"
        option_name = "Fastest route"
    else:
        print("Invalid choice. Please enter 1 or 2.")
        return

    # Timing starts here so user typing time is not included.
    search_start_time = time.time()

    total, route = dijkstra_search(
        graph,
        departure_station,
        destination_station,
        search_type
    )

    search_end_time = time.time()
    search_time = search_end_time - search_start_time

    print()
    print("Activity 1.4 completed successfully.")
    print(f"Departure: {departure_station}")
    print(f"Destination: {destination_station}")
    print(f"Option selected: {option_name}")

    if route:
        if search_type == "cost":
            print(f"Cheapest total cost: {total:g}")
        else:
            print(f"Fastest total journey time: {total:g} minutes")

        print("Route:")
        print(" -> ".join(route))
    else:
        print("No route found between the selected stations.")

    write_search_result(
        departure_station,
        destination_station,
        search_type,
        total,
        route,
        search_time
    )

    print(f"Output file: {OUTPUT_FILE}")
    print(f"Search execution time: {search_time:.6f} seconds")


if __name__ == "__main__":
    main()