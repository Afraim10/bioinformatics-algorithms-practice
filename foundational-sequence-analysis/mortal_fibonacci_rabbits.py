# FIBD: Mortal Fibonacci Rabbits

def dynamic_programmed(filepath: str):
    with open(filepath, "r", encoding="utf-8") as f:
        sequence = f.read().strip()
        n, m = sequence.split(" ")
        n = int(n)
        m = int(m)
        if not n <= 100 or not m <= 20:
            raise ValueError
        ages = [0] * m
        ages[0] = 1
        newborn = ages[0]
        for _ in range(1, n):
            newborn = sum(ages[1:])
            ages = [newborn] + ages[:-1]
        return sum(ages)


if __name__ == "__main__":
    results = dynamic_programmed("rosalind_fibd.txt")
    print(results)
