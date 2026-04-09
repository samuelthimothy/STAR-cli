import argparse

def main():
    parser = argparse.ArgumentParser(
        prog="star",
        description="STAR - Secure Threat Analysis and Response"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    subparsers.add_parser("triage", help="Run basic system triage")

    args = parser.parse_args()

    if args.command == "triage":
        print("Triage command is not implemented yet.")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()