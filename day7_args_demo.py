import argparse

def main():
    parser=argparse.ArgumentParser(description="practice reading terminal flags")

    parser.add_argument("--city", default="panaji",help="city name to display")
    parser.add_argument("--days", type=int, default=1,help="number of days")
    parser.add_argument("--uppercase", action="store_true",help="print output in ALL CAPS")

    args=parser.parse_args()

    message=f"checking {args.days}-day forecast for- {args.city}"

    if args.uppercase:
        message=message.upper()

    print(message)

if __name__=="__main__":
    main()