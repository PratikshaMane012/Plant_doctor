"""
Command-line version of Plant Doctor (no browser needed, fully offline).

Usage:
    python predict.py leaf.jpg              # English
    python predict.py leaf.jpg --lang hi    # Hindi
    python predict.py leaf.jpg --lang mr    # Marathi
"""
import argparse
import sys

from disease_info import UI, get_info
from plant_doctor_core import PlantDoctor


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # so Hindi/Marathi print correctly on Windows

    parser = argparse.ArgumentParser(description="Detect plant leaf disease from a photo.")
    parser.add_argument("image", help="path to a leaf photo (jpg/png)")
    parser.add_argument("--lang", choices=["en", "hi", "mr"], default="en")
    args = parser.parse_args()

    T = UI[args.lang]
    doctor = PlantDoctor()
    results, ms = doctor.predict_file(args.image)
    best = results[0]
    info = get_info(best["label"])
    L = args.lang

    print(f"\n{T['title']}")
    print("-" * 50)
    print(f"{T['crop']}: {info['crop'][L]}")
    print(f"{T['result']}: {info['name'][L]}")
    print(f"{T['cause']}: {info['cause'][L]}")
    print(f"{T['confidence']}: {best['confidence'] * 100:.1f}%")
    if best["confidence"] < 0.60:
        print(f"! {T['low_conf']}")
    print(f"\n{T['symptoms']}: {info['symptoms'][L]}")
    print(f"\n{T['remedy']}:")
    for step in info["remedy"][L]:
        print(f"  - {step}")
    print(f"\n{info['note'][L]}")
    print(f"\n{T['others']}:")
    for r in results[1:]:
        o = get_info(r["label"])
        print(f"  {o['crop'][L]} – {o['name'][L]}: {r['confidence'] * 100:.1f}%")
    print(f"\n{T['time'].format(ms=int(ms))}\n")


if __name__ == "__main__":
    main()
