import subprocess
import sys
from pathlib import Path

from elevator import Elevator, parse_input


SCRIPT_PATH = Path(__file__).with_name("elevator.py")


PARSE_SUCCESS_CASES = [
    {
        "name": "valid input",
        "args": ["start=12", "floor=2,9,1,32"],
        "expected": (12, [2, 9, 1, 32]),
    },
    {
        "name": "empty floor list means no movement",
        "args": ["start=12", "floor="],
        "expected": (12, []),
    },
]


PARSE_ERROR_CASES = [
    {
        "name": "missing start argument",
        "args": ["floor=2,9"],
        "expected_error": "Missing start argument.",
    },
    {
        "name": "missing floor argument",
        "args": ["start=12"],
        "expected_error": "Missing floor argument.",
    },
    {
        "name": "duplicate start argument",
        "args": ["start=12", "start=15", "floor=2,9"],
        "expected_error": "Duplicate start argument.",
    },
    {
        "name": "duplicate floor argument",
        "args": ["start=12", "floor=2,9", "floor=1,3"],
        "expected_error": "Duplicate floor argument.",
    },
    {
        "name": "unknown argument",
        "args": ["start=12", "floor=2,9", "speed=20"],
        "expected_error": "Unknown argument 'speed'.",
    },
    {
        "name": "malformed argument",
        "args": ["start:12", "floor=2,9"],
        "expected_error": "Malformed argument 'start:12'. Expected key=value.",
    },
    {
        "name": "empty start value",
        "args": ["start=", "floor=2,9"],
        "expected_error": "Empty start value.",
    },
    {
        "name": "non-integer floor value",
        "args": ["start=12", "floor=2,a"],
        "expected_error": "Invalid floor value 'a'. Expected a non-negative integer.",
    },
    {
        "name": "negative start value",
        "args": ["start=-1", "floor=2,9"],
        "expected_error": "Invalid start value '-1'. Floors cannot be negative.",
    },
    {
        "name": "negative requested floor",
        "args": ["start=12", "floor=2,-9"],
        "expected_error": "Invalid floor value '-9'. Floors cannot be negative.",
    },
    {
        "name": "blank item in floor list",
        "args": ["start=12", "floor=2,,9"],
        "expected_error": "Invalid floor list. Use comma-separated non-negative integers.",
    },
]


SIMULATION_CASES = [
    {
        "name": "normal travel path",
        "start_floor": 12,
        "requests": [2, 9, 1, 32],
        "expected": (560, [12, 2, 9, 1, 32]),
    },
    {
        "name": "no requests",
        "start_floor": 12,
        "requests": [],
        "expected": (0, [12]),
    },
    {
        "name": "repeated floor still counts as a visit",
        "start_floor": 5,
        "requests": [5, 5],
        "expected": (0, [5, 5, 5]),
    },
]


CLI_CASES = [
    {
        "name": "valid command",
        "args": ["start=12", "floor=2,9,1,32"],
        "expected_return_code": 0,
        "expected_output": "560 12,2,9,1,32",
    },
    {
        "name": "invalid command",
        "args": ["start=12", "floor=2,a"],
        "expected_return_code": 1,
        "expected_output_lines": [
            "Input error: Invalid floor value 'a'. Expected a non-negative integer.",
            "Usage: python elevator.py start=12 floor=2,9,1,32",
        ],
    },
]


def run_parse_success_case(case: dict) -> str | None:
    actual = parse_input(case["args"])
    if actual != case["expected"]:
        return f"expected {case['expected']}, got {actual}"
    return None


def run_parse_error_case(case: dict) -> str | None:
    try:
        parse_input(case["args"])
    except ValueError as error:
        actual_error = str(error)
        if actual_error != case["expected_error"]:
            return f"expected error {case['expected_error']!r}, got {actual_error!r}"
        return None

    return f"expected error {case['expected_error']!r}, but parsing succeeded"


def run_simulation_case(case: dict) -> str | None:
    elevator = Elevator(case["start_floor"])
    elevator.process_requests(case["requests"])
    actual = elevator.get_result()

    if actual != case["expected"]:
        return f"expected {case['expected']}, got {actual}"
    return None


def run_cli_case(case: dict) -> str | None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), *case["args"]],
        capture_output=True,
        text=True,
        check=False,
    )

    if result.returncode != case["expected_return_code"]:
        return (
            f"expected return code {case['expected_return_code']}, "
            f"got {result.returncode}"
        )

    output = result.stdout.strip()

    if "expected_output" in case and output != case["expected_output"]:
        return f"expected output {case['expected_output']!r}, got {output!r}"

    if "expected_output_lines" in case:
        expected_output = "\n".join(case["expected_output_lines"])
        if output != expected_output:
            return f"expected output {expected_output!r}, got {output!r}"

    return None


def run_section(title: str, cases: list[dict], runner) -> tuple[int, int]:
    print(title)
    passed = 0

    for case in cases:
        error = runner(case)
        if error is None:
            print(f"  PASS - {case['name']}")
            passed += 1
        else:
            print(f"  FAIL - {case['name']}")
            print(f"    {error}")

    print()
    return passed, len(cases)


def main() -> int:
    total_passed = 0
    total_cases = 0

    sections = [
        ("Parse Success Cases", PARSE_SUCCESS_CASES, run_parse_success_case),
        ("Parse Error Cases", PARSE_ERROR_CASES, run_parse_error_case),
        ("Simulation Cases", SIMULATION_CASES, run_simulation_case),
        ("CLI Cases", CLI_CASES, run_cli_case),
    ]

    for title, cases, runner in sections:
        passed, count = run_section(title, cases, runner)
        total_passed += passed
        total_cases += count

    print(f"{total_passed}/{total_cases} cases passed")

    if total_passed != total_cases:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
