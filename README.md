# College Placement Advisor AI

An interactive placement and mock-interview assistant built with **Python**, **Hugging Face Transformers**, and **Gradio** as part of the Honeywell Future Skills Edge Program hands-on chatbot session.

## Live Demo
Try the 24/7 live College Placement Advisor AI here: **[Open Live Chatbot](https://huggingface.co/spaces/HarshitaNimje/college-placement-advisor-ai)**

## Features
- Role-based placement guidance (`system` + `user` prompt structure) using `Qwen/Qwen2.5-0.5B-Instruct`.
- Clean web interface powered by Gradio for quick testing.
- Lightweight setup capable of running on standard CPU environments (such as Google Colab).

## Project Structure
- `app.py` — Main chatbot logic and Gradio web UI.
- `requirements.txt` — Python dependencies.
- `README.md` — Project overview and setup instructions.

## Run Locally or in Google Colab
```bash
pip install -r requirements.txt
python app.py
