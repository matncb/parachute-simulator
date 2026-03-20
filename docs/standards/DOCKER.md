# Docker Setup & Protocol

## 1. Requirement
All simulator code runs strictly inside Docker. This ensures binary compatibility with C++ solvers across host OS distributions.

## 2. Dockerfile Layout

```dockerfile
FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    python3 \
    python3-pip \
    git \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip3 install -r requirements.txt

COPY . .
# We build physical models via CMake
RUN mkdir build && cd build && cmake .. && make -j4

CMD ["python3", "main.py"]
```

## 3. Usage
Developers and automated agents will launch testing environments by calling:
`docker-compose up --build`
