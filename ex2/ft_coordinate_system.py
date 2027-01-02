import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = raw.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
            continue

        coords: list[float] = []
        valid = True
        for part in parts:
            try:
                coords.append(float(part))
            except ValueError as e:
                print(f"Error on parameter '{part.strip()}': {e}")
                valid = False
                break
        if valid:
            return (coords[0], coords[1], coords[2])


if __name__ == '__main__':
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    x1, y1, z1 = pos1
    print(f"Got a first typle: {pos1}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")

    center = math.sqrt((x1 - 0) ** 2 + (y1 - 0) ** 2 + (z1 - 0) ** 2)
    print(f"Distance to center: {round(center, 4)}")

    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    x2, y2, z2 = pos2

    center = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    print(f"Distance between the 2 sets of coordinates: {round(center, 4)}")
