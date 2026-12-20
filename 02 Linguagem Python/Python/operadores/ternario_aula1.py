
lockdown = True

grana = 30

# se eu estiver em lockdown e tiver pouca grana, fico em casa, senão, saio.
status = 'Em casa' if lockdown and grana <= 100 else 'Uhuuuu'


print(status)