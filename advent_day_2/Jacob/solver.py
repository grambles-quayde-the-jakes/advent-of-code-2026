from dataclasses import dataclass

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


def main():
    robot_track = RobotTrack(WORKSHOP_WAYPOINTS)

    with open("inputs.txt", "r") as program_file:
        program = program_file.read()

    accumulated_odometer = 0
    for waypoint in program:
        traveled = robot_track.advance_to_next(waypoint)
        print(f"Traveled distance of: {traveled} to next waypoint: {waypoint}")
        accumulated_odometer += traveled

    print(accumulated_odometer)


if __name__ == "__main__":
    main()
