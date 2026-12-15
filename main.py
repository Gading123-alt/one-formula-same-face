import os
from pathlib import Path

ENTRY = (
    "LOCK Mara Venn,34. Reuse: swap 2, never 3.\n"
    "1 TEMPLATE '[FACE],[POSE=shoulders 15deg L],"
    "[WARDROBE=indigo jacket],[SCENE],[CAMERA=85mm 4:5,head 38%],"
    "[STYLE+LIGHT],seed 481516,no text'\n"
    "2 FACE verbatim: oval-long,jaw 0.72x cheeks;eyes 1 eye-width "
    "apart,left 1mm narrower;straight brows,notch in left brow tail;"
    "narrow bridge,upturned tip;thin upper/full lower lip;olive "
    "porous skin,2mm mole below right mouth corner;black center-part "
    "hair,hairline peak 1cm left of center.\n"
    "3 STYLE+LIGHT verbatim: matte gouache,dry-brush edge,palette "
    "only #1D3557/#E9C46A/#F4F1DE/#C8553D;3200K key 10 o'clock 45deg "
    "above eyes,shadow right;#A8DADC rim 4 o'clock;contrast 1.25:1,"
    "no bloom/photoreal skin.\n"
    "4 MARA x3: A rain market+umbrella,mole/notch clear;B night train,"
    "same mole/notch/3200K;C rooftop dawn,jacket off,same peak+rim.\n"
    "5 PASS/FAIL mole side? notch? eye gap=1 eye (likeness drift)? "
    "shadow right (light mismatch)? 4 hexes (palette creep)? 5 "
    "fingers/hand? dry "
    "grain? FAIL=seed+1,1 slot only."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
