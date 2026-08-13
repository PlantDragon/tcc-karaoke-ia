import argparse
import json
import shutil
import time
from pathlib import Path

import torch

# Root directory of the project. 
# This script is stored inside "script_testes", so the project root 
# is one level above this file. 
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Add the project root to Python's module search path so that modules located in the root directory can be imported. 
sys.path.insert(0, str(PROJECT_ROOT))

from MelRoFormer_config import Generate_Karaoke_MusicFiles

# Input folder containing the music files used for benchmarking.
INPUT_FOLDER = Path("musics")


BENCHMARK_INPUT = Path("benchmark_input")
BENCHMARK_OUTPUT = Path("benchmark_output")
BENCHMARK_BATCH_OUTPUT = Path("benchmark_batch_output")

# Music files used in the benchmark.
# Replace these filenames with the music files you want to use for testing.
MUSICS = [
    "music1.mp3",
    "music2.mp3",
    "music3.mp3"
]

def CreateMusicFolderAndCopyMusic (source_file) -> Path:
    """ 
    Create a dedicated input folder for the current benchmark music and copy the source file into it.
    Generate_Karaoke_MusicFiles processes all music files in a folder.
    Therefore, each music file must be placed in a separate folder
    to ensure that only the current music is processed.
    """
    
    if not source_file.exists():
            raise FileNotFoundError(f"Música não encontrada: {source_file}")
    
    # Create a separate folder for the current music.
    current_input = BENCHMARK_INPUT / source_file.stem
    copied_file = current_input / source_file.name
    
    current_input.mkdir(parents=True, exist_ok=True)

    if not copied_file.exists():
        shutil.copy2(source_file, current_input / source_file.name)
        print(f"Música copiada para: {copied_file}")
    else:
        print(f"Cópia já existente: {copied_file}")

    return current_input

def CleanOutputFolder(source_file, device):
    """ 
    Remove the previous benchmark output for a specific music and device. 
    """
     
    current_output = BENCHMARK_OUTPUT / device / source_file.stem

    if current_output.exists():
            shutil.rmtree(current_output)
            print(f"Saída anterior removida: {current_output}")

def CleanOutputBatchFolder(device: str):
    """ 
    Remove the previous batch benchmark output for a device. 
    """

    current_output = BENCHMARK_BATCH_OUTPUT / device

    if not current_output.exists():
        return

    shutil.rmtree(current_output)

    print(f"Saída anterior removida: {current_output}")


def Benchmark(cpu: bool):
    """ 
    Benchmark the source separation process for each individual music. 
    """

    results = []

    device = "CPU" if cpu else "GPU"
    store_dir = BENCHMARK_OUTPUT/device

    for music in MUSICS:
        
        source_file = INPUT_FOLDER / music

        current_input = CreateMusicFolderAndCopyMusic(source_file)
        CleanOutputFolder(source_file, device)
        
        print(f"\nProcessando {music} com {device}", flush=True)

        if not cpu and torch.cuda.is_available():
            torch.cuda.synchronize()

        start = time.perf_counter()

        Generate_Karaoke_MusicFiles(music_folder=str(current_input), output_folder=str(store_dir), force_cpu=cpu)

        if not cpu and torch.cuda.is_available():
            torch.cuda.synchronize()

        elapsed = time.perf_counter() - start

        print(f"{elapsed:.2f} s", flush=True)

        results.append(
            {
                "Music": music,
                "Device": device,
                "Time": elapsed
            }
        )

    return results

def Benchmark_batch(cpu: bool):
    """ 
    Benchmark the source separation process with all music files processed together as a single batch. 
    """

    device = "CPU" if cpu else "GPU"
    store_dir = BENCHMARK_BATCH_OUTPUT/device

    CleanOutputBatchFolder(device)

    print(f"\nAll starting ({device})", flush=True)

    if not cpu and torch.cuda.is_available():
        torch.cuda.synchronize()

    start = time.perf_counter()

    Generate_Karaoke_MusicFiles(music_folder=str(INPUT_FOLDER), output_folder=str(store_dir), force_cpu=cpu)

    if not cpu and torch.cuda.is_available():
        torch.cuda.synchronize()

    elapsed = time.perf_counter() - start

    print(f"{elapsed:.2f} s", flush=True)

    return {
        "Music": "All",
        "Device": device,
        "Time": elapsed
    }



def main():
    """ 
    Parse command-line arguments, run the benchmark, and save the results. 
    """

    parser = argparse.ArgumentParser()

    parser.add_argument("--device", choices=["cpu", "gpu"], required=True,)

    parser.add_argument("--results", required=True, help="Arquivo JSON onde os resultados serão salvos.",)

    args = parser.parse_args()

    force_cpu = args.device == "cpu"
    results = Benchmark(force_cpu)
    results.append(Benchmark_batch(force_cpu))

    result_path = Path(args.results)
    result_path.parent.mkdir(parents=True, exist_ok=True)

    with result_path.open("w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    print(f"\nResultados salvos em: {result_path}")
    
# Run the benchmark when this script is executed directly.
if __name__ == "__main__":
    main()