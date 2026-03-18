import re
import codecs

try:
    with codecs.open('requirements.txt', 'r', encoding='utf-16le') as f:
        content = f.read()
except UnicodeDecodeError:
    with codecs.open('requirements.txt', 'r', encoding='utf-8') as f:
        content = f.read()

lines = content.splitlines()

clean_lines = []
problematic = ['librt', 'pywin32', 'pywinpty', 'colorama']

for line in lines:
    line = line.strip()
    if not line: continue
    if '==' in line:
        pkg = line.split('==')[0]
    else:
        pkg = line
    
    pkg_clean = re.sub(r'[^a-zA-Z0-9\-_\.]', '', pkg)
    
    if pkg_clean.lower() not in problematic and pkg_clean:
        clean_lines.append(pkg_clean)

# Write back in UTF-8
with codecs.open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(clean_lines) + '\n')

print("Successfully cleaned requirements.txt")
