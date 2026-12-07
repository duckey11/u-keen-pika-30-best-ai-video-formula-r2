# makefun anchor a0e2194a59216fafb97bb7c00babf119ec97e4ca round 34601200
import os

ENTRY = '''Milo the Orange Cat and the Rain Lantern
SHEET: small orange tabby (#E8823A)/white chest patch (#FFF3E0)/big green eyes (#2E8B57)/blue knit scarf (#2B5EA7)/1 yellow stripe/round ears/short tail/head=1/3/curious/worried/joyful.
"[action], [camera], [light], Milo <same sheet>, Pixar-style 3D, 9:16 1080x1920, 24fps, warm rim light, slow push-in, motion 0.3, seed 4242, ref milo_ref.png" No extra limbs/morph/text/flicker.
TOOLS: Pika 2.2, Runway Gen-4 ignition only; smooth interp.
SOUND: Milo voice = one warm meow 1.2s, reused identically; rain loop -18dB; chime S2; piano C major 80 BPM -20dB, -16dB S3.
S1 0-4s: walks alone/gentle rain/lantern unlit/low angle. S2 4-8s: lantern ignites gold/rain to sparkles/slow 15° orbit. S3 8-12s: shares light, 2 friends/1 big umbrella/wide shot/piano swells.
FLOW: 1 sheet+ref+seed; 2 write 3 prompts; 3 gen 4s; 4 stitch+mix; 5 QA scarf/eyes/seed/light/voice, fail=regen, max 3x; 6 export 1080x1920 H.264.
CARRY: last frame refs next; seed+sheet+ref reused.
'''

def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
