# INCA-Macroplastics web app

Streamlit web app for the INCA-Macroplastics model: a demonstration tool
for catchment plastic modelling. It simulates plastic waste littering and
mismanagement and its transport over land and in rivers, for four case-study
catchments, with user-adjustable waste management scenarios.

The app is `docs/INCA_Macro_WSL.py`.

## Development Status

This project is currently under active development.

Current development work focuses on code corrections, improving code organisation and portability, refining the application structure, and extending its functionality, including the integration of additional social components.

The repository will be updated as development progresses. Some features and components may therefore be incomplete or subject to change.

## Credits
- Web interface originally developed by François Clayer, Norwegian Institute for Water Research (NIVA).
- Corrections, maintenance, further development and portable setup: Areti Balkoni, NIVA (2026).
- Model: [INCA-Macroplastics in Mobius](https://github.com/NIVANorge/Mobius/tree/master/Applications/IncaMacroplastics_soil).
  Publication: [Clayer et al. (2024)](https://doi.org/10.1088/1748-9326/ad163f)

## What has been corrected compared to the online (AWS) version
- Correct Mobius model file (`.so`): old copies caused the error "Item percentage was not registered with the model".
- Code updated to work with current Python libraries (pandas).
- Weather data (Open-Meteo) request fixed, with a local backup (`weather_cache/`) if the weather service is down.
- Old versions, backups and unused files removed.

## Install and run (Windows with WSL/Ubuntu, or Linux)
The model is a compiled Linux library, so on Windows the app runs in WSL/Ubuntu.

1. **Windows only, one time:** open PowerShell as Administrator, run `wsl --install -d Ubuntu`, restart,
   then open Ubuntu from the Start menu and create a username and password.
2. In Ubuntu, get the code (clone this repository or download it as ZIP and unpack it), then go into the folder:
   ```bash
   cd INCA-Macroplastics-webapp
   ```
3. Install (asks for your Ubuntu password; downloading Python packages takes a while):
   ```bash
   chmod +x setup_inca.sh run_inca.sh
   ./setup_inca.sh
   ```
   It should end with "INCA installation completed successfully" (it also checks that the correct model file is installed).
4. Run:
   ```bash
   ~/INCA-Macro-Local/run_inca.sh
   ```
   Open the Local URL it shows (e.g. `http://localhost:8501`) in your browser. Stop with `Ctrl+C`.

## Technical notes
- On a server: install `requirements.txt` (Python 3.12+) and run `streamlit run docs/INCA_Macro_WSL.py`.
- `docs/Mobius/` contains only the parts of [Mobius](https://github.com/NIVANorge/Mobius) (LGPL-3.0) that this app needs.
