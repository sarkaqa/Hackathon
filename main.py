import sys
from runner.insight_runner import run_from_json

def main():
    if len(sys.argv) < 2:
        print("Please provide a path to the JSON input file.")
        print("Usage: python main.py data/sample_red_card.json")
        sys.exit(1)

    json_path = sys.argv[1]
    run_from_json(json_path)

if __name__ == "__main__":
    main()
