import os

LINE = "Restart required to install updates. Good news: we saved your tab count — 40. Bad news: that is all we saved."

print(LINE)

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as output_file:
    output_file.write(LINE)
