---
title: Deployment
description: Deploy Jarvis2 in production environments
---

# Deployment

Jarvis2 supports multiple deployment strategies for different environments
and scales.

## Docker

The recommended way to deploy Jarvis2 in production. Multi-stage builds
with CPU and GPU (NVIDIA CUDA, AMD ROCm) variants.

[:octicons-arrow-right-24: Docker deployment](docker.md)

## systemd (Linux)

Run Jarvis2 as a managed system service on Linux servers.

[:octicons-arrow-right-24: systemd setup](systemd.md)

## launchd (macOS)

Register Jarvis2 as a launch agent on macOS.

[:octicons-arrow-right-24: launchd setup](launchd.md)

## API Server

Run Jarvis2 as an OpenAI-compatible HTTP server via `jarvis serve`.

[:octicons-arrow-right-24: API server guide](api-server.md)
