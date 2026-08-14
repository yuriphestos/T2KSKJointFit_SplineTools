#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=192
#SBATCH --time=03:00:00
#SBATCH --job-name=t2kskxsecspline
#SBATCH --output=/home/bjargows/links/scratch/logs/spline_output_%j.txt
#SBATCH --mail-type=FAIL


echo "Setting up..."
cd /home/bjargows/devel/T2KSKJointFit_SplineTools/SKReprodInstallScripts
. setup.sh
cd /home/bjargows/devel/T2KSKJointFit_SplineTools/ExampleRunScripts/SKReprod/SK

echo "Running..."
for f in Configs/AtmSample_*.toml; do
  ./BatchRunFile.sh "${f}" &
done
wait
echo "Done"
