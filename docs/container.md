Why does the app run in a container at all?

It keeps the environment identical across everyone's laptops, bundling the app and its dependencies together so we don't hit "works on my machine" issues or local setup conflicts.

Which base image, and why that one?

We used `python:3.12-slim` because it includes the Python runtime we need without the extra size of a full OS image, and pinning the version keeps builds consistent over time.

What does each step in your Dockerfile achieve?

Setting a working directory keeps our files organized inside the container. Copying and installing dependencies before copying the rest of the code lets Docker cache installed packages when we only edit source files. Copying the project brings the app in, exposing the port documents where it listens, and the startup command runs the server on `0.0.0.0` so outside traffic can reach it.