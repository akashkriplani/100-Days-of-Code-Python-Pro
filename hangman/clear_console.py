import os
import subprocess

def clear():
    # Windows uses 'cls' (built into cmd), while Unix/macOS/Linux use 'clear'
    if os.name == 'nt':
        subprocess.run(['cmd', '/c', 'cls'])
    else:
        subprocess.run(['clear'])
