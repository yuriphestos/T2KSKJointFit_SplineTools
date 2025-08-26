export GEANT_DIR=GEANTReWeight

git clone git@github.com:/t2k-software/GEANTReWeight ${GEANT_DIR}
cd ${GEANT_DIR}

make

source ./setup.sh
