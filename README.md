# Weather Prediction Task

A neuroscience experiment for probabilistic classification learning, inspired by Knowlton et al. (1994). Participants predict the weather (sunny or rainy) based on cues presented as cards, receiving feedback after each prediction.

## Features

- Interactive GUI using Tkinter
- Card-based probabilistic weather prediction
- Keyboard and mouse controls
- Automatic saving of trial results to `results.json`
- Option to erase all saved results
- Visual feedback for correct/incorrect predictions
- Designed for up to 50 trials

## How to Run

1. **Install dependencies**  
   - Python 3.x  
   - [Pillow](https://python-pillow.org/) (`pip install pillow`)

2. **Place all image files** (`1.PNG`, `2.PNG`, `3.PNG`, `4.PNG`, `rain.png`, `sun.png`, `w_icon.png`, `white.PNG`) in the project directory.

3. **Run the program**  
   ```sh
   python weather_forecast.py
   ```

## Controls

- **Space**: Draw a card
- **Left Arrow / SUN Button**: Predict sunny weather
- **Right Arrow / RAIN Button**: Predict rainy weather
- **Enter**: Start next trial after cards run out
- **Erase all data**: Permanently erase saved results

## Data

- Results are saved automatically in [`results.json`](results.json).
- You can erase all results using the red button in the GUI.

## Background

> "Amnesic patients and control subjects participated in a study of probabilistic classification learning.  
> In each of three tasks, four different cues were each probabilistically associated with one of two outcomes.  
> On each trial, the cues could appear alone or in combination with other cues and subjects selected the outcome they thought was correct.  
> Feedback was provided after each trial.  
> In each task, the amnesic patients learned gradually to associate the cues with the appropriate outcome at the same rate as control subjects,  
> improving from 50% correct to approximately 65% correct.  
> Presumably because the cue-outcome associations were probabilistic, declarative memory for the outcomes of specific trials was not as useful for performance as the information gradually accrued across trials.  
> Nevertheless, declarative memory does appear to make a contribution to performance when training is extended beyond approximately 50 trials, because with further training control subjects eventually outperformed the amnesic patients."  
> — Knowlton, B. J., Squire, L. R., & Gluck, M. A. (1994). Probabilistic classification learning in amnesia. *Learning & Memory*, 1(2), 106–120.

## License

This project is for educational and research purposes.
