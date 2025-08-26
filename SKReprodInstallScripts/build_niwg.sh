export NIWG_DIR=NIWGReWeight

git clone git@github.com:/t2k-software/NIWGReWeight ${NIWG_DIR}
cd ${NIWG_DIR}
git checkout tags/24.12

mkdir build; cd build; 
cmake ../ -DNEUT_ENABLED=ON
make install

source ./Linux/bin/setup.NIWG.sh
