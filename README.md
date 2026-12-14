# BRUMA

Bruma is a local AI application for computer with limited resources
It uses:
- streamlit as frontend, 
- llama.cpp as inference engine


## quick start

- clone this repo
- create a models folder in project root 
  ```sh
  mkdir models
  ```
- download the model file (.gguf) of your choice and copy it in models folder

- start it
  ```sh
  docker compose up -d
  ```

## Raspberry Pi 5

on my Raspberry Pi 5 (ARM64) 8GB, CPU only no AI module, I have successfully run these models
    - ```gemma-3-1b-it_Q4_K_M.gguf```
    - ```qwen2.5-1.5b-instruct-q4_k_m.gguf```

Using CPU optimized image: ```llama.cpp:server``` and other settings, I got performances of 5~8 token / second

## AMD64 (intel i5)

on my microstar old PC I implemented following stack for running AI in docker container

```
          runtime stack                       
+-----------------------------------------------+
|                                               |
|                  bruma                        |   application layer
|                                               |
+===============================================+ <-- responsibility demarcation point
| NVIDIA Container Toolkit                      |
| Docker compose v5.8.1                         |
| docker-ce 29.10.2                             |   virtualization layer
| containerd v2.4.3                             |   
+-----------------------------------------------+
|                                               |
| NVIDIA driver: v 580.196.11 CUDA v: 13.0      |   OS layer
| kernel: 6.12.121+deb13-amd64                  |
+-----------------------------------------------+
| CPU:Intel i5-7400 @ 3.00 GHz                  |
| CPU RAM: 16GB                                 |
| GPU: NVIDIA GeForce GTX1060                   |   HARDWARE layer
| GPU RAM: 6GB, GP106 core, Pascal architecture |
+-----------------------------------------------+
```

### infrastructure preparation
- GPU driver installation: NVIDIA 580 series from Debian 12 repo
  Last LTS supporting Pascal; security updates until 2028
- Fixed DKMS (dkms status → installed for kernel 6.12.121+deb13-amd64)
- precautions before reboot: 
  - Wrote /etc/modprobe.d/nvidia-wayland.conf with options nvidia-drm
    modeset=1,
  - then update-initramfs -u.
  - move to docker-ce (from docker.io)
- use CUDA-optimized image: ```lama.cpp:server-cuda```          

