# 1. Variables & data types (str, int, float, bool)
team_name = "ImagineCup_W1"     # str
tasks_done = 5                  # int
completion_ratio = 1.0          # float
baseline_ready = True           # bool

print("1. Types:", type(team_name).__name__, type(tasks_done).__name__,
      type(completion_ratio).__name__, type(baseline_ready).__name__)

# 2. Conditionals (if / elif / else)
score = 84
if score >= 90:
    tier = "Distinction"
elif score >= 75:
    tier = "Ready"
else:
    tier = "Needs Practice"
print(f"2. Score {score} -> {tier}")

# 3. Loop (for loop over a list)
modules = ["setup", "variables", "conditionals", "loops", "git"]
for idx, item in enumerate(modules, start=1):
    print(f"3. Module {idx}: {item}")