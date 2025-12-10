from shev_trans import gtrans_mod
from shev_trans import NAME, AUTHOR

print(f"Module: {NAME}, Student: {AUTHOR}")
print(gtrans_mod.TransLate("Hello", "en", "uk"))
print(gtrans_mod.LangDetect("Hello world"))
gtrans_mod.LanguageList("screen", "Привіт")