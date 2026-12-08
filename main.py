import os; out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f: f.write("You don't have to rebuild your whole life today; just wash one dish, send one email, take one honest step.")
