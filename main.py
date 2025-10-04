import subprocess
import sys

def main():
    print("Calculando promedios de features...")
    result = subprocess.run([sys.executable, 'compute_averages.py'], capture_output=True, text=True)
    if result.returncode != 0:
        print("Error al calcular promedios:")
        print(result.stderr)
        return
    print(result.stdout)
    
    print("Iniciando GUI...")
    subprocess.run([sys.executable, 'gui.py'])

if __name__ == "__main__":
    main()