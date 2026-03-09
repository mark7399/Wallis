import os

path = r"c:\Users\god\Desktop\IndexTTS2\webui.py"
try:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 将 num_beams 的默认值从 3 改为 1
    old_str = 'num_beams = gr.Slider(label="num_beams", value=3, minimum=1, maximum=10, step=1)'
    new_str = 'num_beams = gr.Slider(label="num_beams", value=1, minimum=1, maximum=10, step=1)'

    if old_str in content:
        content = content.replace(old_str, new_str)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Successfully updated default num_beams to 1.")
    elif 'value=1' in old_str.replace('value=3', 'value=1') and new_str in content:
        print("num_beams is already set to 1.")
    else:
        print("Could not find the target string to replace num_beams.")

except Exception as e:
    print(f"Error fixing webui.py: {e}")
