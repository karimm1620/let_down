import sys
import time

def play_lirik ():
    lirik = [
        ("You know", 0.09),
        ("You know where you are with", 0.09),
        ("You know where you are with", 0.09),
        ("Florr collapses floating", 0.09),
        ("Bouncing back and", 0.09),
        ("One day...", 0.09),
        ("I am gonna grow wings", 0.09),
        ("A chemical reaction", 0.09),
        ("Hysterical and useless", 0.09),
        ("Hysterical and", 0.09),
        ("Let down and hanging around", 0.09),
        ("Crushed like a bug in the ground", 0.09),
        ("Let down and hanging around", 0.09)
    ]

    delay = [1.8, 2.0, 2.0, 2.3, 0.3, 2.1, 2.3, 2.6, 2.6, 1.8, 1.9, 4.2, 4.2]
    print("\n=== Let Down - Radiohed === ")
    time.sleep(2)
    for i, (line, delayKarakter) in enumerate(lirik):
        for karakter in line :
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delayKarakter)
        time.sleep(delay[i])
        print('')

play_lirik()
