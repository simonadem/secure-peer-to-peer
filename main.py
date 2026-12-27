from networking import host, join
import sys
from peer import chat

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py [host|join]")
        sys.exit(1)

    mode = sys.argv[1].lower()

    if mode == "host":
        conn = host()
    elif mode == "join":
        conn = join()
    else:
        print("Invalid mode. Please use 'host' or 'join'.")
        sys.exit(1)

    try:
        chat(conn)
    except KeyboardInterrupt:
        print('\nThe chat closed')

if __name__ == "__main__":
    main()
