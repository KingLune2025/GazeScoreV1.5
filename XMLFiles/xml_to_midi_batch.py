# xml_to_midi_batch.py
from pathlib import Path
from music21 import converter

root = Path(__file__).parent   # folder where this script lives
count = 0

for path in root.rglob('*'):
    if path.suffix.lower() in {'.xml', '.mxl', '.musicxml'}:
        midi_path = path.with_suffix('.mid')
        try:
            print(f"Converting {path.name} ...")
            score = converter.parse(path)
            score.write('midi', fp=midi_path)
            print(f"  -> {midi_path.name}")
            count += 1
        except Exception as e:
            print(f"  !! Failed on {path.name}: {e}")

print(f"\nFinished. {count} file(s) converted.")
