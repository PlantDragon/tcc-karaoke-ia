from pathlib import Path
import subprocess

# Default folder containing the generated vocal and instrumental tracks.
OUTPUT_FOLDER = Path("output")

def GetFFmpegPath(): 
    """ 
    Find the FFmpeg executable in the system PATH. 
    FFmpeg must be installed separately and added to the system PATH. 
    """ 
    ffmpeg_path = shutil.which("ffmpeg") 
    if ffmpeg_path is None: 
        raise FileNotFoundError( "FFmpeg was not found in the system PATH. " 
                                "Please install FFmpeg and make sure its executable " 
                                "is available through the PATH environment variable." ) 

    return Path(ffmpeg_path)

def EscapeSubtitlePath(subtitle_path: Path) -> str:
    """ 
    Prepare a subtitle file path for use inside an FFmpeg filter. 
    On Windows, the ':' in the drive letter must be escaped because 
    ':' is also used by FFmpeg's filter syntax. 
    """

    escaped_path = subtitle_path.resolve().as_posix()

    # Escape special caracters used by filter sintaxe of FFmpeg.
    escaped_path = escaped_path.replace("\\", "/")
    escaped_path = escaped_path.replace(":", r"\:")
    escaped_path = escaped_path.replace("'", r"\'")

    return escaped_path

def GenerateVideos(_output_folder=OUTPUT_FOLDER):

    ffmpeg_path = GetFFmpegPath()

    for instrumental in _output_folder.rglob("instrumental.wav"):

        music_folder = instrumental.parent
        video_name = music_folder.name

        subtitle = music_folder / "vocals.srt"

        output_video = music_folder / f"{video_name}.mp4"

        if not subtitle.exists():
            print(f"Legenda não encontrada para {video_name}.")
            continue

        if output_video.exists():
            print(f"Pulando {video_name} (vídeo já existe).")
            continue

        subtitle_filter_path = EscapeSubtitlePath(subtitle)

        print(f"Gerando vídeo de {video_name}...")

        command = [
            str(ffmpeg_path),
            "-y",

            # Generate a black 1920x1080 video at 30 FPS.
            "-f", "lavfi",
            "-i", "color=c=black:s=1920x1080:r=30",

            # Use the instrumental track as the audio source.
            "-i", str(instrumental.resolve()),

            # Display the subtitles centered on the screen. 
            # Font: Arial, size 28, white text, black outline, no shadow.
            "-vf",
            (
                f"subtitles=filename='{subtitle_filter_path}'"
                ":force_style="
                "'Alignment=5,"
                "FontName=Arial,"
                "FontSize=28,"
                "PrimaryColour=&HFFFFFF,"
                "OutlineColour=&H000000,"
                "Outline=2,"
                "Shadow=0'"
            ),

            "-c:v", "libx264",
            "-preset", "medium",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",

            # Stop the video when the audio track ends.
            "-shortest",

            str(output_video.resolve())
        ]

        subprocess.run(command, check=True, text=True)

        print(f"Vídeo salvo em {output_video}")


def GenerateVocalVideos(_output_folder=OUTPUT_FOLDER):

    ffmpeg_path = GetFFmpegPath()

    for vocal in _output_folder.rglob("vocals.wav"):

        music_folder = vocal.parent
        video_name = f"{music_folder.name}_vocal"

        subtitle = music_folder / "vocals.srt"

        output_video = music_folder / f"{video_name}.mp4"

        if not subtitle.exists():
            print(f"Legenda não encontrada para {video_name}.")
            continue

        if output_video.exists():
            print(f"Pulando {video_name} (vídeo já existe).")
            continue

        subtitle_filter_path = EscapeSubtitlePath(subtitle)

        print(f"Gerando vídeo de {video_name}...")

        command = [
            str(ffmpeg_path),
            "-y",

            # Generate a black 1920x1080 video at 30 FPS.
            "-f", "lavfi",
            "-i", "color=c=black:s=1920x1080:r=30",

            # Use the vocal track as the audio source.
            "-i", str(vocal.resolve()),

            # Display the subtitles centered on the screen. 
            # Font: Arial, size 28, white text, black outline, no shadow.
            "-vf",
            (
                f"subtitles=filename='{subtitle_filter_path}'"
                ":force_style="
                "'Alignment=5,"
                "FontName=Arial,"
                "FontSize=28,"
                "PrimaryColour=&HFFFFFF,"
                "OutlineColour=&H000000,"
                "Outline=2,"
                "Shadow=0'"
            ),

            "-c:v", "libx264",
            "-preset", "medium",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",

            # Stop the video when the audio track ends.
            "-shortest",

            str(output_video.resolve())
        ]

        subprocess.run(command, check=True, text=True)

        print(f"Vídeo salvo em {output_video}")

# Generate instrumental videos when this script is executed directly.
if __name__ == "__main__":
    GenerateVideos()