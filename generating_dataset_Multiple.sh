#!/bin/sh
#SBATCH -J Ga3Re-bulk
#SBATCH -N 4
#SBATCH -n 112
#SBATCH --ntasks-per-node=28
#SBATCH --partition=sciences
#SBATCH --output=%j.out
#SBATCH --error=%j.err

./MultipleFoutcar2nep.sh . 




