# starved_merge: merge without its named stop

**Changes:** `letterbox/letterbox.py`, the merge level's first two lines (the check for the accepted-word file) removed.

**What breaks:** with the accepted-word file taken away, merge crashes with a traceback instead of stopping by name.

**Which check catches it:** Starve. The prover's take-away test only asks whether the level stops; a crash also stops it. Starve asks whether it *says* what's missing.

This is the real case from the paper: the solver's merge level crashed this way until the stop was added.
