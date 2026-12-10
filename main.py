import os

ENTRY = "Udah makan belum? Pakai jaket, nanti masuk angin — ibu udah bilang seribu kali, kamu dengar nggak sih?"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
