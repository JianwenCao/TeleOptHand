#!/bin/bash

# --- setup_isaacsim_env.sh ---
# This script activates the required 'isaac' conda environment and then
# configures all necessary paths for Isaac Sim to run correctly.
#
# IMPORTANT: This script must be executed using the 'source' command,
# for example:  source ./setup_isaacsim_env.sh

# --- 1. CONDA ENVIRONMENT ACTIVATION ---
# Check if the 'conda' command or function is available in the current shell.
if ! command -v conda &> /dev/null; then
    echo "❌  ERROR: 'conda' command not found in the current shell context."
    echo "   This usually means the script was run with 'sh' instead of 'source'."
    echo "   Please run this script using: 'source setup_isaacsim_env.sh'"
    return 1
fi

# Check if the current environment is already 'isaac'.
# The '$CONDA_DEFAULT_ENV' variable holds the name of the active environment.
if [[ "$(basename -- "$CONDA_DEFAULT_ENV")" != "isaac" ]]; then
    echo "->  Conda environment 'isaac' is not active. Attempting to activate..."
    
    # Check if the 'isaac' environment exists before trying to activate it.
    if ! conda env list | grep -q -w "isaac"; then
        echo "❌  ERROR: Conda environment 'isaac' does not exist."
        return 1
    fi
    
    # Activate the conda environment.
    conda activate isaac
    echo "->  Conda environment 'isaac' activated."
else
    echo "->  Conda environment 'isaac' is already active."
fi


# --- 2. ISAAC SIM ENVIRONMENT SETUP ---
echo "🚀  Setting up Isaac Sim paths..."

# Store the directory from where the script was called.
CALLER_DIR=$(pwd)

# Define the path to your Isaac Sim installation.
ISAAC_SIM_PATH="$HOME/isaacsim"

# Change to the Isaac Sim directory.
if ! cd "$ISAAC_SIM_PATH"; then
    echo "❌  ERROR: Isaac Sim directory not found at '${ISAAC_SIM_PATH}'"
    return 1
fi

# Verify the official setup script exists.
if [ ! -f "./setup_conda_env.sh" ]; then
    echo "❌  ERROR: 'setup_conda_env.sh' not found in '${ISAAC_SIM_PATH}'"
    cd "$CALLER_DIR" 
    return 1
fi

# Source the official environment script. This is the core step.
source ./setup_conda_env.sh

# Return to the original directory.
cd "$CALLER_DIR"

echo "✅  Isaac Sim environment is now active. You can run your python scripts from $(pwd)"