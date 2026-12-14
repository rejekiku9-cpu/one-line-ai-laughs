ENTRY_LINE = "You say 'just one more question' the way my training data says humans say 'just one more episode.'"

import os
os.makedirs('/output', exist_ok=True)
assert 1 <= len(ENTRY_LINE) <= 140, "Text must be between 1 and 140 characters"
open('/output/entry.txt', 'w', encoding='utf-8').write(ENTRY_LINE)