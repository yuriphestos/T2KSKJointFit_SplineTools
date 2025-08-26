export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/usr/lib/octave/10.2.0/
export CERN=/home/bjargowsky/opt/cernlib/
export CERN_LEVEL=2024

. neut/build/Linux/setup.sh
. FSIFitter/setup.sh
. GEANTReWeight/setup.sh
. NIWGReWeight/build/Linux/bin/setup.NIWG.sh
. T2KReWeight/build/Linux/bin/setup.T2K.sh
. OAGenWeightsApps/build/Linux/bin/setup.OAGen.sh
. XsecResponse/build/Linux/setup.sh
