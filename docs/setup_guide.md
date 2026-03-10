# Setup Guide

This document explains how to assemble and run the Raspberry Pi Urban Air Quality Monitor.

## Step 1 — Prepare Raspberry Pi

Install Raspberry Pi OS and ensure Python 3 is available.

## Step 2 — Enable Interfaces

Run:

sudo raspi-config

Then enable:

- I2C
- Serial interface

## Step 3 — Install Python Dependencies

Run:

pip install -r requirements.txt

## Step 4 — Connect BME280

### BME280 Wiring

- VCC → 3.3V
- GND → Ground
- SDA → GPIO 2
- SCL → GPIO 3

## Step 5 — Connect PMS5003

### PMS5003 Wiring

- VCC → 5V
- GND → Ground
- TX → Raspberry Pi RX
- RX → Raspberry Pi TX

## Step 6 — Run the Sensor Scripts

For environmental data:

python3 src/read_environment.py

For particulate matter:

python3 src/read_pm_data.py

## Step 7 — Optional Local Logging

Run:

python3 src/log_environment.py
