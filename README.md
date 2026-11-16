# AI File Organizer

A simple Python desktop app that previews and organizes files into folders.

## Features
- Scan a folder and preview suggested categories before moving anything
- Categorizes by file extension and filename keywords
- Creates category folders automatically
- Avoids overwriting duplicate filenames
- Uses a preview-first workflow

## Requirements
- Python 3.10+ (Tkinter is included in most standard Python installations)

## Run
```bash
python main.py
```

## How it works
This starter project uses lightweight rule-based classification (filename clues + extensions). It is an AI-inspired automation prototype, not a trained machine-learning model. You can later add an ML model or an LLM classifier.

## Safety
Test with a sample folder first. The app moves files from the selected folder into category subfolders; it does not delete files.
