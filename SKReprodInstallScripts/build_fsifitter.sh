export FSI_DIR=FSIFitter

git clone git@github.com:/t2k-software/FSIFitter ${FSI_DIR}
cd ${FSI_DIR}

make

source ./setup.sh
