export XSECRS_DIR=XsecResponse

git clone git@github.com:/t2k-software/XsecResponse ${XSECRS_DIR}
cd ${XSECRS_DIR}

mkdir build && cd build
cmake ..

make -j8
make install

. ./Linux/setup.sh
