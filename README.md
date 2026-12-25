# AI Hand Gesture Controlled Virtual Whiteboard

An interactive virtual whiteboard that uses computer vision and hand gesture recognition to allow users to draw on a digital canvas without touching the screen.

## Features

- Real-time hand tracking using MediaPipe.
- Index-finger-controlled drawing.
- Smooth drawing using coordinate smoothing.
- Multiple pen colors.
- Gesture-based toolbar selection.
- Eraser and clear canvas options.
- Save drawings as PNG images.

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate into the project:

   ```bash
   cd AI_Virtual_Whiteboard
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate it on Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Project

```bash
python main.py
```

Make sure your webcam is connected.

## Controls

| Action | Control |
|---|---|
| Draw | Raise index finger |
| Select toolbar | Raise index and middle fingers |
| Quit | Q |

## Future Improvements

- Pinch-to-click interaction.
- Adjustable brush size.
- More gesture controls.
- Full-screen whiteboard interface.