from pathlib import Path
from unittest.mock import patch

import tools

demo = Path("demo.txt")
demo.write_text("apple\nbanana\napple\n", encoding="utf-8")
try:
    assert "demo.txt:2: banana" in tools.search_files("banana")
    with patch("tools.confirm", return_value=True):
        tools.edit_file("demo.txt", "apple", "kiwi")  # two matches: refused
        assert "kiwi" not in demo.read_text(encoding="utf-8")
        tools.edit_file("demo.txt", "banana", "kiwi")
    assert "kiwi" in demo.read_text(encoding="utf-8")
    print("All tests passed")
finally:
    demo.unlink()