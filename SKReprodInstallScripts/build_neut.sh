export NEUT_DIR=neut

git clone git@github.com:/neut-devel/neut ${NEUT_DIR}
cd  ${NEUT_DIR}
git checkout tags/5.8.0

mkdir build; cd build;
../src/configure --prefix=$(readlink -f Linux)
make -j 8
make install

source ./Linux/setup.sh
