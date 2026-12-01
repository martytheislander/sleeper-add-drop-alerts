import sys
import tokenize
from pathlib import Path
from typing import List, Tuple

BASELINE = 0
ROOTS = (Path("backend"),)


def count_comments() -> Tuple[List[str], int]:
    violations = []
    count = 0
    for root in ROOTS:
        for path in sorted(root.rglob("*.py")):
            with tokenize.open(path) as handle:
                file_count = sum(
                    1
                    for token in tokenize.generate_tokens(handle.readline)
                    if token.type == tokenize.COMMENT
                )
            if file_count:
                violations.append(f"{path}: {file_count} comments")
                count += file_count
    return violations, count


def main() -> int:
    violations, count = count_comments()
    if count > BASELINE:
        print("Comment budget exceeded:")
        print("\n".join(f"  {item}" for item in violations))
        print(f"  baseline: {BASELINE}; current: {count}")
        print("Remove comments or add them as ADR documentation instead.")
        return 1
    print(f"Comment budget OK: {count}/{BASELINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
