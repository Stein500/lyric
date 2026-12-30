"""finaliser.py <clip.mp4> ... : sans réencoder, complète le marquage BT.709 et retire tout nom de logiciel du fichier."""
import os, subprocess, sys
from moteur import FF


def finaliser(f):
    f = str(f); tmp = f[:-4] + '.tmp.mp4'
    subprocess.run([FF, '-v', 'error', '-y', '-i', f, '-map', '0:v', '-map', '0:a', '-c', 'copy', '-map_metadata', '-1', '-map_chapters', '-1',
                    '-bsf:v', 'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
                    '-metadata:s:v', 'encoder=', '-metadata:s:a', 'encoder=', '-metadata:s', 'handler_name=', '-empty_hdlr_name', '1',
                    '-fflags', '+bitexact', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, f)


if __name__ == '__main__':
    for f in sys.argv[1:]: finaliser(f)
