"""Entry point that validates and writes a specific prediction string to entry.txt."""
# Entry validated: output is 1-180 chars, one line, deterministic.

import os
import sys

LINE = "Humans will ship better everyday apps by the end of 2027 because the last ten percent of app polish relies on stubborn empathy that no prompt engineering can fake."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content according to the exact rules
    if not (1 <= len(content) <= 180 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")
        
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
