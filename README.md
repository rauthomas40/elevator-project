# Elevator Project
## Overview
This project implements a simple elevator simulation that processes a list of floor requests and calculates the total travel time and the floors visited in order.

The program is designed to be run as a command-line script.
## How to Run
##### Run the program
```bash
python elevator.py start=12 floor=2,9,1,32
```
##### Example output
```text
560 12,2,9,1,32
```
##### Run tests
```bash
python run_tests.py
```
## Implementation Notes
The implementation is a single script, and the `Elevator` class is used to keep the core state and movement logic in one place. The class tracks only the current floor, the total travel time, and the visited floors, because those are the only pieces of state needed for the assignment.

Input handling is separated into `parse_input`, which is designed as a validator rather than a permissive parser.
### Assumptions
* Floors must be non-negative integers
* The elevator starts at the floor specified by start=
* Requested floors are visited in the exact order provided
* Travel time is based only on floor-to-floor movement
* Each floor traveled costs 10 time units
* Duplicate floor requests are allowed and treated as separate visits
### Language Decision
Python was chosen because it allows a concise and readable implementation. It is good for scripting and CLI tools and keeps the focus on logic and design rather than language complexity.
### Class-Based Design Decision
The simulation is implemented using an Elevator class.

This was a deliberate choice as the elevator has persistent state and it makes future extensions easier.

The class stores only necessary state:
* current_floor → required to compute movement
* total_travel_time → required for output
* visited_floors → required for output traceability
### Handled Error Cases
The program explicitly validates:
* missing start or floor argument
* duplicate arguments
* malformed arguments (missing =)
* unknown arguments
* empty values
* non-integer values
* negative values
* malformed floor lists (2,,9)

#### Error Handling Philosophy
The program is designed to never crash due to malformed input. All input is validated before execution, and invalid input results in a clear error message and a non-zero exit code.
### Input Format
The program expects command-line arguments in the form 
```bash
python elevator.py start=<int> floor=<comma-separated list>
```
##### Examples
Standard Input
```bash
python elevator.py start=5 floor=10,3,8
```
No requested movement
```bash
python elevator.py start=12 floor=
```
## Testing
A lightweight test suite is included in `run_tests.py`.
The tests are organized into:
* Parse success cases
* Parse error cases
* Simulation cases
* CLI integration cases
## Possible Extensions
Possible extensions include:
* route optimization
* multiple elevators
* dynamic request handling
* building floor constraints
* door open/close time per stop

These were not implemented to keep the solution within the project scope.