import os
import subprocess
import sys

def build():
    # Helper to run nuitka
    main_script = os.path.join(os.path.dirname(__file__), "main.py")
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "dist", "interface_a")
    
    # Ensure dist exists
    os.makedirs(output_dir, exist_ok=True)
    
    command = [
        sys.executable, "-m", "nuitka",
        "--onefile",
        "--standalone",
        "--remove-output",
        "--enable-plugin=pyqt6",
        "--include-package=shared",
        f"--output-dir={output_dir}",
        "--output-filename=InterfaceA.exe",
        main_script
    ]
    
    print(f"Building Interface A: {' '.join(command)}")
    try:
        subprocess.check_call(command)
        print("Build successful!")
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")

if __name__ == "__main__":
    build()
