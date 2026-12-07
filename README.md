# super-journey

Run the example with `python simple_agent.py`. The agent treats each task as
a file name under `./files` relative to the current working directory. It reads
existing files and warns about missing ones; it does not move or modify files.
As in the example, `plan_and_act` returns `True` after processing all tasks,
even when files are missing.

Run the tests with `python -m unittest`.