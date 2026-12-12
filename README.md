# BRUMA

Bruma is a local AI application for computer with limited resources
It uses:
- streamlit as frontend, 
- llama.cpp as inference engine, and 
- qdrant as vector DB

Successfully tested on Raspberry Pi 5 with qwen2.5 1.5b and gemma 3 1b

## quick start

- clone this repo
- create a models folder in project root 
  ```sh
  mkdir models
  ```
- download the model file and copy in models folder, I've used both
    - ```gemma-3-1b-it_Q4_K_M.gguf``` and
    - ```qwen2.5-1.5b-instruct-q4_k_m.gguf```

- start it
  ```sh
  docker compose up -d
  ```
