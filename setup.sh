#!/bin/bash
# 100% Host-Isolated Setup Script

echo "Initializing Appliance-Grade Setup..."
docker compose --profile toolkit run --rm setup
echo "Setup Complete. Run 'docker compose --profile dev up -d' to start."
