# Music Genre Classification — Flask App (Your Bachelor Project)

This folder is a **ready-to-run** structure for your music genre classification web app built with Flask.

It organizes your backend (`app.py`), frontend (`templates/music.html`), expected data files (`my.dat`, `Music Genres/`), and runtime folders (`uploads/`, `samples/`). You can run it locally in minutes.

---

## 📁 Project Structure

```
music-genre-app/
├─ app.py
├─ requirements.txt
├─ .gitignore
├─ templates/
│  └─ music.html
├─ uploads/                 # runtime: Flask saves uploaded audio here
├─ Music Genres/            # one subfolder per genre (used for label mapping)
│  └─ README_PLACEHOLDER.txt
├─ samples/
│  └─ classical.wav         # sample file for testing
└─ extras/
   └─ test.html             # optional audio playback test page
```

> **Important:** `my.dat` (your serialized dataset/features) is **required** by `app.py` but purposely not committed. Place it in the **project root (same level as `app.py`)** before running.

---

## ✅ Prerequisites

- Python 3.9+ installed
- A terminal (PowerShell on Windows / bash on macOS/Linux)
- `my.dat` file available (place it next to `app.py`)
- A populated `Music Genres/` folder with one subfolder per class used when you created `my.dat` (e.g., `classical`, `rock`, `jazz`, ...). Folder names become labels.

---

## 🚀 Setup & Run (Step-by-Step)

### 1) Open a terminal in the project folder
- **Windows:** Right-click inside `music-genre-app/` → “Open in Terminal/PowerShell”
- **macOS/Linux:** `cd /path/to/music-genre-app`

### 2) Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate
python -m pip install --upgrade pip
```

**macOS / Linux (bash):**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

> If `scipy` fails to build on Windows, upgrade tools: `python -m pip install --upgrade pip setuptools wheel` and retry `pip install -r requirements.txt`.

### 4) Put required data in place
- Copy **`my.dat`** → `music-genre-app/my.dat`
- Ensure **`Music Genres/`** exists and contains **one subfolder per genre** used when creating `my.dat`:
  ```
  Music Genres/
    classical/
    rock/
    jazz/
    ...
  ```

### 5) Start the Flask app
```bash
python app.py
```
If successful, you’ll see:
```
Model loaded. Check http://127.0.0.1:5000/
 * Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
```

### 6) Use the web UI
- Open `http://127.0.0.1:5000/` in your browser
- Click **Choose…** to upload an audio file (`.wav`, `.mp3`, `.ogg`)
- Click **Predict!** → The server extracts MFCCs and responds with the predicted genre

---

## 🔎 Verify Everything Works

1. **Homepage renders**: You should see “Music Genre Classification” with an upload button.
2. **Upload test**: Try `samples/classical.wav` to verify the upload/preview.
3. **Prediction**: After clicking **Predict!**, you should get a label like “This song is classified as a classical” (label depends on `my.dat` + `Music Genres/` mapping).

---

## 🧰 Troubleshooting

- **`FileNotFoundError: my.dat`**
  - Ensure `my.dat` is in the project root (next to `app.py`). The app loads it at startup.

- **`FileNotFoundError: Music Genres`** OR label mapping looks wrong
  - Create `Music Genres/` and add **one subfolder per genre** with **exact names** matching the classes used in `my.dat`.
  - The code reads folder names to build an index→label mapping.

- **`uploads` folder missing**
  - Create an empty `uploads/` folder (already provided here). Flask saves uploaded files there.

- **`python_speech_features` / `scipy` installation issues**
  - Update pip/tooling and retry:
    ```bash
    python -m pip install --upgrade pip setuptools wheel
    pip install -r requirements.txt
    ```

- **Template not found (`music.html`)**
  - Ensure it’s at `templates/music.html`. Flask requires `templates/` by default.

- **No prediction / 500 error**
  - Check the terminal stack trace.
  - Confirm the uploaded file is a valid audio format the app can read (`.wav` preferred).
  - Confirm `my.dat` is compatible with your current features pipeline.

---

## 🗂️ Optional: Keep a second test page

The `extras/test.html` file is a simple audio playback page for quick browser tests. It’s **not used** by Flask, but handy to confirm your browser can play `wav/mp3` locally.

Open it directly in your browser (double-click) and ensure audio plays.

---

## 📦 Preparing for GitHub

1. **Do not commit** large audio datasets or `my.dat` (already ignored in `.gitignore`).
2. Add a project **screenshot/GIF** of the web UI in action (drag it into README).
3. Include a short **demo** section: steps to run + sample prediction output.
4. (Optional) Add `Procfile` + `runtime.txt` if you plan to deploy on Render/Heroku.

---

## 🔒 Notes on Data & Licensing

- Ensure you have rights to any audio you upload.
- If you publish a dataset in your repo, include its license or a link to the source.

---

Happy building!

---

## 🧱 Rebuild `my.dat` if missing (one-time)

If you don't have `my.dat`, you can recreate it from your WAV folders:

1) Put WAVs under `Music Genres/<genre>/...` (e.g., `Music Genres/classical/*.wav`).
2) Activate the virtual env and install deps (`pip install -r requirements.txt`).
3) Run:
```bash
python build_my_dat.py
```
This will write `my.dat` and print the class mapping (1-based).

> If your predictions show wrong labels, make sure `app.py` also uses `sorted(os.listdir('Music Genres'))` for consistent label mapping.
