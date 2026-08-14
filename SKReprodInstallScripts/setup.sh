module load StdEnv/2023  gcc/12.3  openmpi/4.1.5 root
module load octave/7.2.0
export CERN_LEVEL=2025
export CERN=/home/bjargows/devel/T2KSKJointFit_SplineTools/SKReprodInstallScripts/cernlib/build
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/cvmfs/soft.computecanada.ca/easybuild/software/2023/x86-64-v4/MPI/gcc12/openmpi4/octave/7.2.0/lib/octave/7.2.0

. neut/build/Linux/setup.sh
. FSIFitter/setup.sh
. GEANTReWeight/setup.sh
. NIWGReWeight/build/Linux/bin/setup.NIWG.sh
. T2KReWeight/build/Linux/bin/setup.T2K.sh
. OAGenWeightsApps/build/Linux/bin/setup.OAGen.sh
. XsecResponse/build/Linux/setup.sh
