from pathlib import Path
import argparse
import json

import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ai_images"
OUT.mkdir(exist_ok=True)

PROMPTS = {
    "g1": "forward-facing dashcam photo on a Vietnamese residential street, one school-age child pedestrian with a small backpack, full body clearly visible in foreground while stepping from behind a parked city bus, child is short and visibly younger than adults, bus and child both fully recognizable, realistic road safety photo",
    "g2": "forward-facing dashcam photo, Hanoi at night during heavy rain, one full-body adult pedestrian clearly crossing the foreground in front of a city bus, person sharply visible and separate from vehicles, wet asphalt reflections and street lights",
    "g3": "realistic forward-facing dashcam photograph, narrow Vietnamese alley, parked cars and city bus, several people walking, clear daytime",
    "g4": "forward-facing dashcam photo on a Vietnamese road in dense fog, a large city bus clearly visible ahead occupying the left half of the road, full recognizable bus with windshield and wheels, one full-body pedestrian in a bright red jacket standing on the right shoulder, both subjects clearly separated, realistic road safety photo",
    "g5": "realistic forward-facing dashcam photograph, crowded Vietnamese city street at rush hour, buses, cars and pedestrians, realistic traffic",
}
NEGATIVE = "watermark, text, logo, illustration, cartoon, extra limbs, distorted face, distorted hands, duplicate people, duplicate vehicles, blurry subject"

parser = argparse.ArgumentParser(description=__doc__)
valid_files = [f"{group}_{index:02d}.png" for group in PROMPTS for index in range(1, 6)]
parser.add_argument("--files", nargs="+", choices=valid_files,
                    help="Generate only these images; defaults to the full 25-image set")
parser.add_argument("--seed-offset", type=int, default=0,
                    help="Add an offset to each deterministic seed for alternate candidates")
args = parser.parse_args()
targets = args.files or valid_files

device = "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float16 if device == "cuda" else torch.float32
pipe = StableDiffusionPipeline.from_pretrained(
    "segmind/tiny-sd",
    torch_dtype=dtype,
    safety_checker=None,
)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
pipe.enable_attention_slicing()
if device == "cuda":
    pipe.enable_model_cpu_offload()
else:
    pipe.to(device)

record_path = ROOT / "data" / "class_pack" / "genai" / "generation_record.json"
record = json.loads(record_path.read_text(encoding="utf-8")) if record_path.exists() else {
    "model": "segmind/tiny-sd",
    "revision": "unknown",
    "scheduler": "DPMSolverMultistepScheduler",
    "steps": 10,
    "guidance_scale": 7.5,
    "size": [512, 512],
    "negative_prompt": NEGATIVE,
    "groups": {},
}

for name in targets:
    group, index_text = name[:-4].split("_")
    image_index = int(index_text)
    prompt = PROMPTS[group]
    seed = 174000 + args.seed_offset + list(PROMPTS).index(group) * 100 + image_index
    generator = torch.Generator(device=device).manual_seed(seed)
    result = pipe(
        prompt,
        negative_prompt=NEGATIVE,
        width=512,
        height=512,
        num_inference_steps=10,
        guidance_scale=7.5,
        generator=generator,
    )
    result.images[0].save(OUT / name)
    rows = record["groups"].setdefault(group, [])
    rows[:] = [row for row in rows if row["file"] != name]
    rows.append({"file": name, "seed": seed, "prompt": prompt, "device": f"{device} ({dtype})"})
    rows.sort(key=lambda row: row["file"])
    print(f"Generated {name}", flush=True)

record_path.parent.mkdir(parents=True, exist_ok=True)
record_path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
