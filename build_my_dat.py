from __future__ import division, print_function
import os
import pickle
import numpy as np
from python_speech_features import mfcc
import librosa  # reads .au/.wav/.mp3/ogg/flac

def extract_feature(audio_path, target_sr=22050):
    sig, rate = librosa.load(audio_path, sr=target_sr, mono=True)
    feats = mfcc(sig, rate, winlen=0.020, appendEnergy=False)  # (T, D)
    cov = np.cov(np.matrix.transpose(feats))                   # (D, D)
    mean_vec = feats.mean(0)                                   # (D,)
    return (mean_vec, cov)

def main(data_dir='Music Genres', out_file='my.dat'):
    genres = [g for g in sorted(os.listdir(data_dir)) if os.path.isdir(os.path.join(data_dir, g))]
    if not genres:
        raise RuntimeError("No genre subfolders found under 'Music Genres/'")

    entries = 0
    with open(out_file, 'wb') as f:
        for idx, genre in enumerate(genres, start=1):  # 1-based class index
            gdir = os.path.join(data_dir, genre)
            audio_files = [p for p in os.listdir(gdir)
                           if p.lower().endswith(('.wav', '.au', '.mp3', '.ogg', '.flac'))]
            if not audio_files:
                print('[WARN] No audio files in:', gdir)
                continue
            for af in audio_files:
                path = os.path.join(gdir, af)
                try:
                    mean_vec, cov = extract_feature(path)
                    pickle.dump((mean_vec, cov, idx), f)
                    entries += 1
                except Exception as e:
                    print('[SKIP]', path, '->', e)
    print('Wrote', entries, 'entries to', out_file)
    print('Class mapping (1-based):')
    for i, g in enumerate(genres, start=1):
        print(f'  {i} -> {g}')

if __name__ == '__main__':
    main()
