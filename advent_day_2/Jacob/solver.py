from dataclasses import dataclass
from collections import Counter

WORKSHOP_WAYPOINTS = "roygbv"


@dataclass
class Node:
    next_node: Node | None
    value: str


class RobotTrack:
    def __init__(self, waypoints):
        head_node = Node(None, waypoints[0])

        current_node = head_node
        for waypoint in waypoints[1:]:
            new_node = Node(None, waypoint)
            current_node.next_node = new_node
            current_node = new_node

        current_node.next_node = head_node

        self.current_node = head_node

    def advance_to_next(self, waypoint: str) -> int:
        odometer = 1
        assert self.current_node.next_node is not None
        self.current_node = self.current_node.next_node

        while self.current_node.value != waypoint:
            odometer += 1
            assert self.current_node.next_node is not None
            self.current_node = self.current_node.next_node

        return odometer


def maximize_distance(waypoints: str, program: str):
    new_program = ""
    counted_waypoints = Counter(program)
    print(counted_waypoints)

    for waypoint in waypoints[0:1] + waypoints[::-1][:-1]:
        total_number_of_waypoint = counted_waypoints.get(waypoint)
        if total_number_of_waypoint is None:
            continue
        new_program += waypoint * total_number_of_waypoint

    return new_program


def main():
    robot_track = RobotTrack(WORKSHOP_WAYPOINTS)

    with open("inputs.txt", "r") as program_file:
        program_original = program_file.read()
        program = maximize_distance(WORKSHOP_WAYPOINTS, program_original)

    accumulated_odometer = 0
    for waypoint in program:
        traveled = robot_track.advance_to_next(waypoint)
        print(f"Traveled distance of: {traveled} to next waypoint: {waypoint}")
        accumulated_odometer += traveled

    print(accumulated_odometer)


if __name__ == "__main__":
    main()
