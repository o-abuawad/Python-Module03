#!/usr/bin/python3
import sys

if __name__ == '__main__':
    print("== Player Score Analytics ===")
    if len(sys.argv) == 1:
        print(f"No scores provided. Usage: python3 {sys.argv[0]} <score1> <score2> ...")
    else:
        scores = []
        try:
            for arg in sys.argv[1:]:
                scores.append(int(arg))
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores)}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")
            if len(sys.argv) == 1:
                print(f"No scores provided. Usage: python3 {sys.argv[0]} <score1> <score2> ...")
        except ValueError:
            for arg in sys.argv[1:]:
                print(f"Invalid parameter: {arg}")
            print(f"No scores provided. Usage: python3 {sys.argv[0]} <score1> <score2> ...")
