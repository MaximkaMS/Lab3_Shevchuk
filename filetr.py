import json
import os
import re
from shev_trans import gtrans_mod, deep_mod_v1, deep_mod_v2

MODULES = {"google": gtrans_mod, "deep1": deep_mod_v1, "deep2": deep_mod_v2}

def main():
    try:
        with open("config.json", "r") as f: cfg = json.load(f)
    except:
        print("Config error"); return

    fname = cfg.get("file_name")
    if not os.path.exists(fname): print("File not found"); return

    with open(fname, "r", encoding="utf-8") as f: text = f.read()

    chars = len(text)
    words = len(re.findall(r'\w+', text))
    sents = len(re.findall(r'[.!?]+', text))

    print(f"File: {fname}\nSize: {chars} chars, {words} words, {sents} sentences")
    print(f"Lang: {gtrans_mod.LangDetect(text[:100], 'lang')}")
    print("-" * 20)

    limit = cfg.get("limit_chars", 1000)
    text_to_trans = text[:limit]

    mod_name = cfg.get("module_name")
    translator = MODULES.get(mod_name, gtrans_mod)
    target = cfg.get("target_language", "en")

    res = translator.TransLate(text_to_trans, "auto", target)

    if cfg.get("output") == "screen":
        print(f"Translation ({mod_name} -> {target}):\n{res}")
    else:
        with open(f"translated_{target}.txt", "w", encoding="utf-8") as f: f.write(res)
        print("Ok")

if __name__ == "__main__":
    main()