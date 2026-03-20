import sys


class Elevator:
    FLOOR_TRAVEL_TIME = 10

    def __init__(self, start_floor: int):
        self.current_floor = start_floor
        self.total_travel_time = 0
        self.visited_floors = [start_floor]

    def move_to_floor(self, target_floor: int) -> None:
        distance = abs(self.current_floor - target_floor)
        self.total_travel_time += distance * self.FLOOR_TRAVEL_TIME
        self.current_floor = target_floor
        self.visited_floors.append(target_floor)

    def process_requests(self, requests: list[int]) -> None:
        for floor in requests:
            self.move_to_floor(floor)

    def get_result(self) -> tuple[int, list[int]]:
        return self.total_travel_time, self.visited_floors


def parse_non_negative_int(value: str, field_name: str) -> int:
    if value == "":
        raise ValueError(f"Empty {field_name} value.")

    try:
        parsed_value = int(value)
    except ValueError as exc:
        raise ValueError(
            f"Invalid {field_name} value '{value}'. Expected a non-negative integer."
        ) from exc

    if parsed_value < 0:
        raise ValueError(
            f"Invalid {field_name} value '{value}'. Floors cannot be negative."
        )

    return parsed_value


def parse_input(args: list[str]) -> tuple[int, list[int]]:
    start_value = None
    floor_value = None

    for arg in args:
        if "=" not in arg:
            raise ValueError(f"Malformed argument '{arg}'. Expected key=value.")

        key, value = arg.split("=", 1)

        if key == "start":
            if start_value is not None:
                raise ValueError("Duplicate start argument.")
            start_value = value
        elif key == "floor":
            if floor_value is not None:
                raise ValueError("Duplicate floor argument.")
            floor_value = value
        else:
            raise ValueError(f"Unknown argument '{key}'.")

    if start_value is None:
        raise ValueError("Missing start argument.")

    if floor_value is None:
        raise ValueError("Missing floor argument.")

    start_floor = parse_non_negative_int(start_value, "start")

    if floor_value == "":
        return start_floor, []

    request_floors = []
    for floor_text in floor_value.split(","):
        cleaned_floor = floor_text.strip()
        if cleaned_floor == "":
            raise ValueError(
                "Invalid floor list. Use comma-separated non-negative integers."
            )
        request_floors.append(parse_non_negative_int(cleaned_floor, "floor"))

    return start_floor, request_floors


def main() -> int:
    try:
        start_floor, requests = parse_input(sys.argv[1:])
    except ValueError as error:
        print(f"Input error: {error}")
        print("Usage: python elevator.py start=12 floor=2,9,1,32")
        return 1

    elevator = Elevator(start_floor)
    elevator.process_requests(requests)

    total_time, visited = elevator.get_result()
    print(total_time, ",".join(str(floor) for floor in visited))
    return 0


if __name__ == "__main__":
    sys.exit(main())
