def text_stats(text: str) -> dict:
    return {
        "characters_total": len(text),
        "characters_no_spaces": len(text.replace(" ", "")),
        "words": len(text.split()),
        "lines": len(text.splitlines()),
    }

if __name__ == "__main__":
    sample = "Keep the streak alive.\nOne commit at a time."
    stats = text_stats(sample)
    for key, value in stats.items():
        print(f"{key.replace('_', ' ').capitalize()}: {value}")
