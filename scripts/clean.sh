#!/bin/bash

echo "Cleaning project artifacts..."

find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
find . -type f -name "*.log" -delete

echo "Cleanup complete."