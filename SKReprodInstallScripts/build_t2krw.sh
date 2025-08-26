export T2KRW_DIR=T2KReWeight

git clone git@github.com:/t2k-software/T2KReWeight ${T2KRW_DIR}
cd ${T2KRW_DIR}
git checkout tags/24.12

mkdir build; cd build;
cmake ../ -DNEUT_ENABLED=ON -DNIWG_ENABLED=ON -DGEANTReWeight_ENABLED=ON
make -j 8
make install

source ./Linux/bin/setup.T2K.sh
