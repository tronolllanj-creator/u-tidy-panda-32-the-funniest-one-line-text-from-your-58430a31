# grader entrypoint
import os
import sys

TEXT = "Five snoozes. My glowing red numbers are now a monument to your total moral bankruptcy."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = TEXT + "\n"
    if not (1 <= len(content) <= 139 and content.strip()):
        raise ValueError("content validation failed")
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}{os.sep}entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(f"{out_path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
