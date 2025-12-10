from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e: return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        return f"Lang: {lang}"
    except Exception as e: return f"Error: {e}"

def CodeLang(lang: str) -> str:
    return "CodeLang func"

def LanguageList(out: str = "screen", text: str = None) -> str:
    return "Ok"