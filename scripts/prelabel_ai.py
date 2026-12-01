import argparse
from pathlib import Path
import xml.etree.ElementTree as ET

from PIL import Image
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
AI_DIR = ROOT / "ai_images"
OUTPUT = AI_DIR / "boxes.xml"
parser = argparse.ArgumentParser(description="Prelabel selected images without replacing other annotations")
parser.add_argument("--files", nargs="+", help="Only process these files from ai_images/")
args = parser.parse_args()
model = YOLO("yolo11n.pt")

if OUTPUT.exists():
    root = ET.parse(OUTPUT).getroot()
else:
    root = ET.Element("annotations")
    ET.SubElement(root, "version").text = "1.1"
    meta = ET.SubElement(root, "meta")
    task = ET.SubElement(meta, "task")
    ET.SubElement(task, "name").text = "Day17-ai-images"
image_nodes = {node.get("name"): node for node in root.findall("image")}

allowed = {0: "person", 2: "car", 5: "bus", 7: "car"}
paths = [AI_DIR / name for name in args.files] if args.files else sorted(AI_DIR.glob("g?_*.png"))
for path in paths:
    if not path.is_file() or path.parent != AI_DIR:
        parser.error(f"Image not found in ai_images/: {path.name}")
    with Image.open(path) as image:
        width, height = image.size
    image_node = image_nodes.get(path.name)
    if image_node is None:
        image_node = ET.SubElement(root, "image", {
            "id": str(len(image_nodes)), "name": path.name,
            "width": str(width), "height": str(height),
        })
        image_nodes[path.name] = image_node
    else:
        image_node.set("width", str(width))
        image_node.set("height", str(height))
        for child in list(image_node):
            image_node.remove(child)
    for result in model.predict(path, conf=0.25, iou=0.45, verbose=False):
        for box in result.boxes:
            class_id = int(box.cls.item())
            if class_id not in allowed:
                continue
            xtl, ytl, xbr, ybr = map(float, box.xyxy[0].tolist())
            box_width = xbr - xtl
            box_height = ybr - ytl
            if box_width < 20 or box_height < 20:
                continue
            box_node = ET.SubElement(image_node, "box", {
                "label": allowed[class_id],
                "occluded": "0",
                "z_order": "0",
                "xtl": str(round(xtl, 1)),
                "ytl": str(round(ytl, 1)),
                "xbr": str(round(xbr, 1)),
                "ybr": str(round(ybr, 1)),
            })
            ET.SubElement(box_node, "attribute", {"name": "truncated"}).text = "false"
            ET.SubElement(box_node, "attribute", {"name": "source"}).text = "auto"

ET.indent(root, space="  ")
ET.ElementTree(root).write(OUTPUT, encoding="utf-8", xml_declaration=True)
print(f"Prelabelled {len(paths)} images")
