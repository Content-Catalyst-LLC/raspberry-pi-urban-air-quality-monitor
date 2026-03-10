# Raspberry Pi Urban Air Quality Monitor

An open-source Raspberry Pi urban air quality monitor for PM2.5 sensing, urban heat island analysis, local logging, and sustainability-oriented environmental monitoring.

This project is designed as a reproducible prototype for engineers, students, and researchers interested in urban climate sensing, edge computing, and neighborhood-scale environmental monitoring.

## SDG Alignment

Primary:

SDG 11 — Sustainable Cities and Communities  
SDG 13 — Climate Action

Supporting:

- SDG 9 — Industry, Innovation and Infrastructure

Reliable urban policy depends on environmental visibility. This project demonstrates how low-cost edge devices can expand local awareness of pollution, heat, and atmospheric conditions.

## System Overview

The urban monitoring system uses a Raspberry Pi as a local processing node that reads environmental sensors, stores observations, and supports lightweight analytics.

Typical monitored variables include:

- temperature
- humidity
- pressure
- particulate matter (PM1.0 / PM2.5 / PM10)

The system can log data locally and support later analysis, dashboards, or cloud export.

## Hardware Components

- Raspberry Pi 4 or Raspberry Pi Zero 2 W
- BME280 environmental sensor
- PMS5003 air quality sensor
- microSD card
- power supply or solar power system
- optional Wi-Fi or LoRa connectivity

## System Architecture

The monitoring system follows an edge-computing pipeline:

Environmental Sensors → Raspberry Pi → Local Storage / Analytics → Optional Dashboard / Cloud Export

The Raspberry Pi acts as a local urban observation node capable of supporting long-term climate and air-quality monitoring.

## Repository Structure

raspberry-pi-urban-air-quality-monitor/

README.md
LICENSE
requirements.txt

src/
  read_environment.py
  read_pm_data.py
  log_environment.py
  heat_island_check.py
  climate_api_example.py

docs/
  setup_guide.md
  deployment_notes.md
  sensor_notes.md

data/
  example_urban_environment_data.csv

hardware/

## Applications

This prototype supports several environmental and engineering applications:

- neighborhood air quality monitoring
- urban heat island observation
- environmental education
- community climate sensing
- edge-computing experiments for sustainable cities

## License

This project is released under the MIT License.

## Sustainable Catalyst

This project is part of the Sustainable Catalyst Sustainability Engineering Series.
