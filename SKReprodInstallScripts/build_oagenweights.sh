export OAGEN_DIR=OAGenWeightsApps

git clone git@github.com:t2k-software/OAGenWeightsApps ${OAGEN_DIR}
cd ${OAGEN_DIR}
#git checkout tags/24.12
git checkout c1608fd

mkdir build; cd build;
cmake ../
make
make install

source ./Linux/bin/setup.OAGen.sh
