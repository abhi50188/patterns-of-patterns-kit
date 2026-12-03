# rebuilt_lane: a look-alike lane that rebuilt a part instead of sharing it

**Changes:** `summary/shape.txt` and `summary/union.py`. The combine level reads the rules itself, and the lane no longer has a read level.

**What breaks:** nothing visible. The lane still runs, still ends, and still writes the same summary. It has simply stopped being built like its family: the rules are read inside the combine step instead of just before it, by a level of their own.

**Which check catches it:** Parts ("summary: no read level"). The prover would pass this lane; it ends, connects and can match its own docs. Clean asks whether it's still built the same way as the lanes it looks like.
