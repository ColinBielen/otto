import os

def analyze_files(path: str, max_files: int = 50):
    file_data = []
    total_files = 0

    for root, _, files in os.walk(path):
        for f in files:
            if f.startswith(".") or "venv" in root:
                continue

            full = os.path.join(root, f)
            total_files += 1

            try:
                size = os.path.getsize(full)
            except:
                size = 0

            file_data.append({
                "path": full,
                "size": size
            })

            if len(file_data) >= max_files:
                break

        if len(file_data) >= max_files:
            break
    
    return sorted(file_data, key=lambda x: x["size"], reverse=True)
