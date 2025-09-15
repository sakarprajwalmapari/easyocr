import os

def generate_annotations(data_dir, output_file):
    with open(output_file, "w") as f:
        for class_name in sorted(os.listdir(data_dir)):
            class_path = os.path.join(data_dir, class_name)
            if not os.path.isdir(class_path):
                continue
            label = class_name.replace("class_", "")  # extract actual label
            for img in sorted(os.listdir(class_path)):
                if img.lower().endswith((".jpg", ".png", ".jpeg")):
                    img_path = os.path.join(class_path, img)
                    f.write(f"{img_path}\t{label}\n")

# generate annotation files
generate_annotations("data/train", "train_annotation.txt")
generate_annotations("data/val", "val_annotation.txt")

print("Annotation files generated: train_annotation.txt, val_annotation.txt")
