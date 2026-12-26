from pathlib import Path

ENTRY = 'Simmer chicken backs, kombu and ginger 40 minutes, whisk in miso-sesame tare, cook fresh noodles 90 seconds, top with ajitama egg, scallions and chili oil, and warm the bowl so the last sip stays hot.'

def main():
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
