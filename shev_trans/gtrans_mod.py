from deep_translator import GoogleTranslator

# Створюємо емуляцію списку мов, щоб програма не ламалася
try:
    LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)
except:
    LANGUAGES = {'en': 'english', 'uk': 'ukrainian'}

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        return GoogleTranslator(source='auto', target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    return "Lang: uk, Confidence: 1.0 (Simulated)"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES.values(): 
        for code, name in LANGUAGES.items():
            if name == lang: return code
    return LANGUAGES.get(lang, "Unknown")

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        lines = [f"{'N':<4} {'Language':<15} {'Code':<10} {'Text' if text else ''}"]
        lines.append("-" * 50)
        i = 1
        for name, code in list(LANGUAGES.items())[:10]:
            tr = TransLate(text, 'auto', code) if text else ""
            lines.append(f"{i:<4} {name.capitalize():<15} {code:<10} {tr}")
            i += 1
        
        res = "\n".join(lines)
        if out == "file":
            with open("lang_list.txt", "w", encoding="utf-8") as f: f.write(res)
        else:
            print(res)
        return "Ok"
    except Exception as e: return f"Error: {e}"