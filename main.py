import sys
from A10_TLib import mergeSort


def readValues(PFilename: str) -> list[int]:
    values: list[int] = []
    with open(PFilename, "r", encoding="utf-8") as file:
        for line in file:
            stripped = line.strip()
            if stripped:
                values.append(int(stripped))
    return values


def displayValues(PLabel: str, PFilename: str, PValues: list[int]) -> None:
    formatted = ", ".join(str(v) for v in PValues)
    print(f"{PLabel} '{PFilename}' -> {formatted}")


def main() -> None:
    print("Program starting.")
    if len(sys.argv) == 2:
        filename = sys.argv[1]
        print(f"The filename '{filename}' was passed via CLI.")
    else:
        filename = input("Insert filename: ")

    raw_values = readValues(filename)
    displayValues("Raw", filename, raw_values)

    asc_values = raw_values.copy()
    mergeSort(asc_values, True)
    displayValues("Ascending", filename, asc_values)

    desc_values = raw_values.copy()
    mergeSort(desc_values, False)
    displayValues("Descending", filename, desc_values)


if __name__ == "__main__":
    main()
