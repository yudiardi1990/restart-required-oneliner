import os

LINE = "Restart required to install updates. Don't worry — before closing, we carefully saved the number of your tabs: 40. Not the tabs. Just the number. You're welcome."

print(LINE)

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as output_file:
    output_file.write(LINE)
