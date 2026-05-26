"""Remove BOM and the redundant coding header from all .py files"""
import os
import glob

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
count = 0

for py_file in glob.glob(os.path.join(root, '**', '*.py'), recursive=True):
    # Skip __pycache__, build, dist, scratch
    if any(skip in py_file for skip in ['__pycache__', 'build', 'dist', 'scratch']):
        continue
    
    with open(py_file, 'rb') as f:
        raw = f.read()
    
    modified = False
    
    # Remove UTF-8 BOM if present
    if raw.startswith(b'\xef\xbb\xbf'):
        raw = raw[3:]
        modified = True
    
    # Remove the "# -*- coding: utf-8 -*-\n" line if it's the first line
    lines = raw.split(b'\n')
    if lines and lines[0].strip() == b'# -*- coding: utf-8 -*-':
        lines = lines[1:]
        # Remove empty line after coding header if present
        if lines and lines[0].strip() == b'':
            # Only remove if the NEXT line is not also empty (preserve intentional spacing)
            pass
        raw = b'\n'.join(lines)
        modified = True
    
    if modified:
        with open(py_file, 'wb') as f:
            f.write(raw)
        rel = os.path.relpath(py_file, root)
        print(f"Fixed: {rel}")
        count += 1

print(f"\nTotal files fixed: {count}")
