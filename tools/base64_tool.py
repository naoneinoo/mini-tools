import base64
import sys


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python tools/base64_tool.py encode \"text\"")
        print("  python tools/base64_tool.py decode \"base64\"")
        sys.exit(1)

    mode = sys.argv[1].lower()
    value = sys.argv[2]

    if mode == "encode":
        out = base64.b64encode(value.encode()).decode()
        print(out)
    elif mode == "decode":
        out = base64.b64decode(value.encode()).decode()
        print(out)
    else:
        print("Mode harus: encode atau decode")
        sys.exit(1)


if __name__ == "__main__":
    main()
