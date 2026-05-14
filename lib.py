import time

def conta(finish, pausa):
    report = ""
    if finish < 10 or finish > 100:
        finish = 60
    if pausa < 1 or pausa > 5:
        pausa = 2
    for i in range(finish + 1):
        report = report + " zzz "
        if i%5 == 0:
            report = report + "\n"
        time.sleep(pausa)
    return report



