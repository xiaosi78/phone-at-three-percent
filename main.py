import os

ENTRY = "Don't let me die at 3% holding your brother's last voicemail unheard; plug me in and finally press play before I take him with me."


def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
