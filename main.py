import os

LINE = (
    "2/10: adulthood is a subscription you never signed up for, childhood "
    "was the free trial, every month costs more, and canceling is not an option."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
