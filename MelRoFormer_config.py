import sys
from pathlib import Path

# Path to the external Music Source Separation repository. Change if needed.
repo_path = Path(__file__).parent / "Music-Source-Separation-Training"

# Add the repository to Python's module search path so that its
# inference module can be imported.
sys.path.insert(0, str(repo_path))

from inference import proc_folder

# Configuration files for the Mel-Band RoFormer model.
CONFIG_PATH = r"Music-Source-Separation-Training\configs\model\config_vocals_mel_band_roformer_kj.yaml"
CONFIG_PATH_CPU = r"Music-Source-Separation-Training\configs\model\config_vocals_mel_band_roformer_kj_cpu.yaml"

# Path to the pre-trained Mel-Band RoFormer checkpoint.
#
# The checkpoint is not included in the Git repository due to its file size.
# It should be downloaded separately and placed in the "model_checkpoint"
# folder at the root of the project.
CHECKPOINT = r"model_checkpoint\MelBandRoformer.ckpt"

# Whether the instrumental track should also be extracted.
GET_INSTRUMENTAL = True

def Generate_Karaoke_MusicFiles(music_folder = r"input", output_folder = r"output", force_cpu = False):
    """
    Generate vocal and instrumental tracks from the input music.

    Parameters
    ----------
    music_folder : Path or str
        Folder containing the input audio files.

    output_folder : Path or str
        Folder where the separated audio files will be stored.

    force_cpu : bool
        If True, forces processing on the CPU instead of the GPU.
    """
    # Select the model configuration according to the processing device.
    # config = CONFIG_PATH_CPU if force_cpu else CONFIG_PATH
    
    args = Config_MelRoFormer(CONFIG_PATH, CHECKPOINT, music_folder, output_folder, force_cpu, GET_INSTRUMENTAL)
    proc_folder(args)

def Config_MelRoFormer (config_path, start_checkpoint, music_folder, output_folder, force_cpu = False, get_instrumental = True):
    """
    Create the configuration dictionary required by the inference
    function from the Music Source Separation repository.
    """

    args = {
    "model_type": "mel_band_roformer",
    "config_path": config_path,
    "start_check_point": start_checkpoint,
    "input_folder": music_folder,
    "store_dir": output_folder,
    "extract_instrumental": get_instrumental,
    "force_cpu": force_cpu}

    return args

# Run the karaoke generation when this script is executed directly.
if __name__ == "__main__":
    Generate_Karaoke_MusicFiles()