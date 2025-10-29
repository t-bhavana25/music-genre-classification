from __future__ import division, print_function
import os
import operator
import pickle
from collections import defaultdict

import numpy as np
from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
from python_speech_features import mfcc
import librosa  # read .au/.wav/.mp3/etc.

app = Flask(__name__)

# -------- Load dataset (my.dat) --------
dataset = []

def loadDataset(path):
    try:
        with open(path, 'rb') as f:
            while True:
                try:
                    dataset.append(pickle.load(f))
                except EOFError:
                    break
    except FileNotFoundError:
        print(f"[WARN] '{path}' not found. Build it with: python build_my_dat.py")

_basepath = os.path.dirname(__file__)
_my_dat_path = os.path.join(_basepath, "my.dat")
loadDataset(_my_dat_path)
print("Loaded entries in dataset:", len(dataset))
print('Model loaded. Check http://127.0.0.1:5000/')

# -------- Distance / neighbors --------
def distance(instance1, instance2, k):
    mm1, cm1 = instance1[0], instance1[1]
    mm2, cm2 = instance2[0], instance2[1]
    d  = np.trace(np.dot(np.linalg.inv(cm2), cm1))
    d += np.dot(np.dot((mm2 - mm1).transpose(), np.linalg.inv(cm2)), (mm2 - mm1))
    d += np.log(np.linalg.det(cm2)) - np.log(np.linalg.det(cm1))
    d -= k
    return float(d)

def getNeighbors(trainingSet, instance, k):
    distances = []
    for x in range(len(trainingSet)):
        dist = distance(trainingSet[x], instance, k) + distance(instance, trainingSet[x], k)
        distances.append((trainingSet[x][2], dist))
    distances.sort(key=operator.itemgetter(1))
    k = min(k, len(distances))
    if k == 0:
        return []
    return [distances[i][0] for i in range(k)]

def nearestClass(neighbors):
    votes = {}
    for cls in neighbors:
        votes[cls] = votes.get(cls, 0) + 1
    return sorted(votes.items(), key=operator.itemgetter(1), reverse=True)[0][0]

# -------- Routes --------
@app.route('/', methods=['GET'])
def index():
    return render_template('music.html')

@app.route('/predict', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return "No file part 'image' found in request.", 400
    f = request.files['image']
    if f.filename == '':
        return "No selected file.", 400

    uploads_dir = os.path.join(_basepath, 'uploads')
    os.makedirs(uploads_dir, exist_ok=True)
    file_path = os.path.join(uploads_dir, secure_filename(f.filename))
    f.save(file_path)
    print("Saved to:", file_path)

    # Build label map from genre folders only
    results = defaultdict(int)
    i = 1
    genres_dir = os.path.join(_basepath, "Music Genres")
    if not os.path.isdir(genres_dir):
        return ("'Music Genres' folder not found next to app.py. "
                "Create it with one subfolder per genre and rebuild my.dat."), 500
    for folder in sorted(os.listdir(genres_dir)):
        full = os.path.join(genres_dir, folder)
        if os.path.isdir(full):
            results[i] = folder
            i += 1
    print("results map:", results)

    # Read audio (librosa handles .au/.wav/.mp3/ogg/flac)
    try:
        sig, rate = librosa.load(file_path, sr=22050, mono=True)
    except Exception as e:
        return f"Unable to read audio. Error: {e}", 400

    # Feature extraction (same MFCC pipeline)
    mfcc_feat = mfcc(sig, rate, winlen=0.020, appendEnergy=False)
    covariance = np.cov(np.matrix.transpose(mfcc_feat))
    mean_matrix = mfcc_feat.mean(0)
    feature = (mean_matrix, covariance, 0)

    # Predict
    if len(dataset) == 0:
        return ("Model has no data to compare against (dataset is empty). "
                "Run: python build_my_dat.py"), 500
    neighbors = getNeighbors(dataset, feature, 8)
    if not neighbors:
        return ("Model has no data to compare against (no neighbors). "
                "Rebuild my.dat with build_my_dat.py."), 500
    pred = nearestClass(neighbors)
    if pred not in results:
        return (f"Predicted class index {pred} not found in label map. "
                f"Verify 'Music Genres/' subfolders and rebuild my.dat with the same sorted order."), 500

    print("predicted genre =", pred, "class =", results[pred])
    return "This song is classified as a " + str(results[pred])

if __name__ == '__main__':
    app.run(threaded=False, debug=True)
